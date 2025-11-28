import undetected_chromedriver as uc
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, WebDriverException
from bs4 import BeautifulSoup
from urllib.parse import quote_plus
import time
import threading
import os

# Import the Pydantic model from its new, decoupled location
from app.schemas.dorking import DorkingResult

# --- Caching Configuration ---
_cache = {}
_cache_lock = threading.Lock()
CACHE_EXPIRY_SECONDS = 3600  # Cache entries expire after 1 hour

# --- DTOs (Data Transfer Objects) ---
class DorkingError(Exception):
    """Custom exception for dorking-related errors."""
    pass

# --- Driver Management ---
_driver_instance = None
_driver_lock = threading.Lock()

def get_driver():
    """
    Initializes and returns a singleton undetected-chromedriver instance.
    """
    global _driver_instance
    with _driver_lock:
        if _driver_instance is None:
            print("Initializing non-headless Chrome browser for dorking...")
            try:
                _driver_instance = uc.Chrome(headless=False, use_subprocess=True)
                _driver_instance.set_page_load_timeout(30)
            except Exception as e:
                print(f"CRITICAL: Failed to initialize Chrome Driver: {e}")
                raise DorkingError("Failed to initialize Chrome Driver. Is Google Chrome installed?")
        return _driver_instance

def shutdown_driver():
    """Shuts down the chrome driver if it's running."""
    global _driver_instance
    with _driver_lock:
        if _driver_instance:
            print("Shutting down Chrome browser...")
            try:
                _driver_instance.quit()
            except Exception as e:
                print(f"Error during driver shutdown: {e}")
            finally:
                _driver_instance = None

def run_dorking_query(query: str) -> list[DorkingResult]:
    """
    Performs a Google dorking query and scrapes the results, returning a list of DorkingResult models.
    """
    normalized_query = query.lower()

    # --- 1. Check Cache ---
    with _cache_lock:
        if normalized_query in _cache:
            cached_entry = _cache[normalized_query]
            if time.time() - cached_entry['timestamp'] < CACHE_EXPIRY_SECONDS:
                print(f"Service: Returning cached results for: '{query}'")
                # Ensure cached items are also returned as DorkingResult models
                return [DorkingResult(**data) for data in cached_entry['results']]

    # --- 2. Prepare the Request ---
    encoded_query = quote_plus(query)
    url = f"https://www.google.com/search?q={encoded_query}"

    print(f"Service: Performing live dorking query for: '{query}'")

    # --- 3. Perform the HTTP Request ---
    driver = get_driver()
    if driver is None:
        raise DorkingError("Chrome Driver is not available.")
        
    try:
        driver.get(url)
        print("\nACTION REQUIRED: Please solve any CAPTCHA in the opened Chrome window.\n")
        WebDriverWait(driver, 60).until(EC.presence_of_element_located((By.ID, "search")))
        print("Search results page detected. Scraping...")
        time.sleep(2) 
        response_html = driver.page_source
    except TimeoutException:
        raise DorkingError("Timeout: Failed to find search results page. Please solve the CAPTCHA faster.")
    except Exception as e:
        shutdown_driver()
        raise DorkingError(f"An unexpected error occurred during scraping: {e}")
    
    # --- 4. Parse and Scrape ---
    soup = BeautifulSoup(response_html, 'html.parser')
    results_data = []
    main_results_container = soup.find('div', id='search')
    if main_results_container:
        for result_div in main_results_container.find_all('div', class_=['g', 'xpd', 'MjjYud', 'Ww4FFb', 'V7Sr0']):
            title_tag = result_div.find('h3')
            link_tag = result_div.find('a', href=True)
            snippet_container = result_div.find('div', class_='VwiC3b')
            snippet_text = snippet_container.get_text(separator=' ', strip=True) if snippet_container else None
            if title_tag and link_tag and snippet_text:
                link = link_tag['href']
                if link.startswith('http') and "google.com/search" not in link:
                    results_data.append({
                        "title": title_tag.get_text(),
                        "link": link,
                        "snippet": snippet_text
                    })
    
    # Convert dicts to Pydantic models before caching and returning
    results_models = [DorkingResult(**data) for data in results_data]

    # --- 5. Store in Cache ---
    # We cache the raw dicts to avoid potential serialization issues with Pydantic models in some cache backends
    with _cache_lock:
        _cache[normalized_query] = {
            'timestamp': time.time(),
            'results': results_data
        }

    return results_models

# Register shutdown hook
import atexit
atexit.register(shutdown_driver)
