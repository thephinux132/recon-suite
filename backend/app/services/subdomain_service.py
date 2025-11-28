import time
import threading
import subprocess
import os

# Import the Pydantic model for consistent return types
from app.schemas.subdomain import Subdomain

# --- Caching Configuration ---
_cache = {}
_cache_lock = threading.Lock()
CACHE_EXPIRY_SECONDS = 3600  # Cache entries expire after 1 hour

class SubdomainEnumerationError(Exception):
    """Custom exception for subdomain enumeration errors."""
    pass

def _run_subfinder(domain: str) -> list[str]:
    """
    Internal function to run the subfinder tool and return a list of subdomains.
    """
    output_filename = f"subfinder_output_{os.getpid()}.txt"
    try:
        # --- Security: Use a well-defined command list to prevent command injection ---
        command = [
            "subfinder",
            "-d", domain,
            "-o", output_filename,
            "-silent"  # Suppress progress bar and metadata
        ]

        print(f"Service: Executing command: {' '.join(command)}")

        # --- Security: Set a timeout to prevent denial-of-service via long scans ---
        process = subprocess.run(
            command,
            check=True,         # Raise CalledProcessError on non-zero exit codes
            capture_output=True,# Capture stdout/stderr
            text=True,          # Decode stdout/stderr as text
            timeout=300         # 5-minute timeout
        )

        # Read the results from the temporary file
        with open(output_filename, 'r') as f:
            subdomains = [line.strip() for line in f if line.strip()]
        
        return sorted(subdomains)

    except FileNotFoundError:
        # --- Error Handling: subfinder is not installed or not in PATH ---
        error_msg = "The 'subfinder' tool is not installed or not in the system's PATH. Please install it to use the subdomain enumeration feature."
        print(f"ERROR: {error_msg}")
        raise SubdomainEnumerationError(error_msg)

    except subprocess.CalledProcessError as e:
        # --- Error Handling: subfinder exited with an error ---
        error_msg = f"Subfinder failed. Stderr: {e.stderr.strip()}"
        print(f"ERROR: {error_msg}")
        raise SubdomainEnumerationError(error_msg)

    except subprocess.TimeoutExpired:
        # --- Error Handling: subfinder took too long to run ---
        error_msg = f"Subdomain scan for '{domain}' timed out after 5 minutes."
        print(f"ERROR: {error_msg}")
        raise SubdomainEnumerationError(error_msg)
    
    finally:
        # --- Cleanup: Ensure the temporary file is deleted ---
        if os.path.exists(output_filename):
            os.remove(output_filename)


def enumerate_subdomains(domain: str) -> list[Subdomain]:
    """
    Finds subdomains for a given domain using subfinder and returns them.
    Includes in-memory caching to avoid re-scanning the same domain.
    """
    normalized_domain = domain.lower()

    # --- 1. Check Cache ---
    with _cache_lock:
        if normalized_domain in _cache:
            cached_entry = _cache[normalized_domain]
            if time.time() - cached_entry['timestamp'] < CACHE_EXPIRY_SECONDS:
                print(f"Service: Returning cached subdomains for: '{domain}'")
                return [Subdomain(name=s) for s in cached_entry['subdomains']]

    print(f"Service: Performing live subdomain enumeration for: '{domain}'")

    # --- 2. Run Enumeration ---
    # This now calls our internal, secure subfinder wrapper
    found_subdomains_list = _run_subfinder(domain)

    if not found_subdomains_list:
        print(f"Service: No subdomains found for '{domain}'.")

    # --- 3. Store in Cache ---
    with _cache_lock:
        _cache[normalized_domain] = {
            'timestamp': time.time(),
            'subdomains': found_subdomains_list
        }

    # --- 4. Return as Pydantic Models ---
    return [Subdomain(name=s) for s in found_subdomains_list]