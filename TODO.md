# Recon Suite - TODO

This file outlines the future work and planned features for the Recon Suite application.

## Immediate Next Steps

- [ ] **Fix HIBP API Key Loading:** The backend is currently not loading the `HIBP_API_KEY` from the `.env` file. This needs to be debugged so the Email Breach Check feature is fully functional.
- [ ] **Install `subfinder`:** The Subdomain Enumeration service depends on the `subfinder` binary. Add instructions to the README on how to install it.

## Future OSINT Modules

Based on the goal of creating an educational OSINT tool, here are the next modules to be implemented:

- [ ] **Username / Social Media Recon:**
    - **Goal:** Check for the existence of a username across various social media platforms.
    - **Tool:** Integrate the `sherlock` command-line tool.
    - **Backend:** Create a `sherlock_service.py` that runs the tool as a subprocess.
    - **Frontend:** Create a `UsernameReconPage.tsx` with an input for the username and a display for the results (links to profiles found).

- [ ] **IoT Device Search:**
    - **Goal:** Allow users to query for Internet of Things (IoT) devices using the Shodan API.
    - **Tool:** Use the official `shodan` Python library.
    - **Backend:**
        - Add `SHODAN_API_KEY` to the configuration.
        - Create a `shodan_service.py` to wrap the Shodan API calls.
        - Create API endpoints for searching hosts (e.g., `/api/v1/osint/iot/search?query=...`).
    - **Frontend:** Create an `IoTReconPage.tsx` for entering Shodan search queries and displaying the results.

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
