# Recon Suite - TODO

This file outlines the future work and planned features for the Recon Suite application.

## Immediate Next Steps

- [x] **Email Breach Check Feature Removed:** The HIBP-based email breach check feature was removed as it requires a paid API key, which is outside the project's constraints.

- [x] **Install `subfinder`:** The Subdomain Enumeration service depends on the `subfinder` binary. Add instructions to the README on how to install it.

## Available OSINT Modules

- [x] **WHOIS Lookup:**
    - **Goal:** Look up public registration data for a domain name.
    - **Tool:** Implemented using the `python-whois` library.
    - **Backend:** A `whois_service.py` and API endpoint are in place.
    - **Frontend:** A `WhoisPage.tsx` provides the UI.

- [x] **Shodan Search:**
    - **Goal:** Search for internet-connected devices and services using Shodan.
    - **Tool:** Implemented using the official `shodan` Python library.
    - **Backend:** A `shodan_service.py` and API endpoint are in place, requiring a `SHODAN_API_KEY`.
    - **Frontend:** A `ShodanPage.tsx` provides the UI.

## Future OSINT Modules

Based on the goal of creating an educational OSINT tool, here are the next modules to be implemented:

- [ ] **Username / Social Media Recon:**
    - **Goal:** Check for the existence of a username across various social media platforms.
    - **Tool:** Integrate the `sherlock` command-line tool.
    - **Backend:** Create a `sherlock_service.py` that runs the tool as a subprocess.
    - **Frontend:** Create a `UsernameReconPage.tsx` with an input for the username and a display for the results (links to profiles found).

- [ ] **Subdomain Takeover Scan:**
    - **Goal:** After finding subdomains, check if any are vulnerable to subdomain takeover.
    - **Tool:** Integrate the `subzy` command-line tool.
    - **Backend:** Create a service to run `subzy` on the list of subdomains found by `subfinder`.
    - **Frontend:** Add a "Scan for Takeover" button to the Subdomain enumeration results page.

## General Improvements

- [ ] **UI/UX Enhancements:** Improve the display of results, add more loading indicators, and create a more polished user interface.
- [ ] **Error Handling:** Provide more specific and user-friendly error messages on the frontend.
- [ ] **Backend Caching:** The current in-memory cache is temporary. Implement a more persistent caching solution (e.g., using Redis) for expensive API calls.
- [ ] **Documentation:** Expand the README with more detailed setup instructions and explanations of each tool.
