# Recon Suite

A security reconnaissance tool designed for educational purposes, integrating various OSINT (Open Source Intelligence) techniques.

## Features

-   **Google Dorking**: Automatically generates and executes Google Dork queries to find sensitive information related to a domain.
-   **Subdomain Enumeration**: Discovers subdomains for a given domain using `subfinder`.
-   **WHOIS Lookup**: Retrieves public registration data for a domain name.
-   **Shodan Search**: Discovers internet-connected devices and services using Shodan's powerful search engine.

## Project Structure

This project is divided into two main components:

-   **`frontend/`**: The user interface, built with React and TypeScript.
-   **`backend/`**: The API server, built with FastAPI and Python.

## Getting Started

Follow these instructions to set up and run the Recon Suite.

### Prerequisites

*   **Python 3.9+** (for the backend)
*   **Node.js 18+ and npm** (for the frontend)
*   **Go 1.18+** (for `subfinder` tool)
*   **Shodan API Key**: Obtain a free developer API key from [https://account.shodan.io/register](https://account.shodan.io/register). This is required for the Shodan Search feature.

### Installation

#### 1. Backend Setup

1.  Navigate to the `backend/` directory:
    ```bash
    cd backend/
    ```
2.  Create and activate a Python virtual environment:
    ```bash
    python -m venv venv
    .\venv\Scripts\activate  # On Windows
    source venv/bin/activate # On macOS/Linux
    ```
3.  Install backend dependencies:
    ```bash
    pip install -r requirements.txt
    ```
4.  Create a `.env` file based on `.env.example` and configure your settings.

#### 2. Frontend Setup

1.  Navigate to the `frontend/` directory:
    ```bash
    cd frontend/
    ```
2.  Install frontend dependencies:
    ```bash
    npm install
    ```

#### 3. Subfinder Installation (for Subdomain Enumeration)

**Subfinder** is a passive subdomain enumeration tool that integrates with various online sources. It is required for the Subdomain Enumeration feature of this suite.

##### **Option 1: Install using Go (Recommended)**

This method ensures you get the correct version and handles dependencies efficiently.

1.  **Install Go**:
    If you don't have Go installed, download and run the installer from the official Go website: `https://golang.org/dl/`
    Verify installation by opening a new terminal and typing `go version`.

2.  **Install Subfinder**:
    Open a terminal and run the following command:
    ```bash
    go install -v github.com/projectdiscovery/subfinder/v2/cmd/subfinder@latest
    ```
    The `subfinder.exe` executable will typically be placed in `%USERPROFILE%\go\bin` (e.g., `C:\Users\YourUsername\go\bin`).

3.  **Add Go bin directory to PATH (if needed)**:
    If `subfinder` is not recognized, add `%USERPROFILE%\go\bin` to your system's PATH environment variable.
    *   Search for "Environment Variables" in the Windows search bar.
    *   Click "Environment Variables...".
    *   Under "User variables for <Your Username>", edit the "Path" variable.
    *   Add `%USERPROFILE%\go\bin` (or the full path) as a new entry.
    *   Restart your terminal for changes to take effect.

##### **Option 2: Download Pre-built Binaries**

This is a quicker method if you prefer not to install Go.

1.  **Download Latest Release**:
    Go to the Subfinder GitHub releases page: `https://github.com/projectdiscovery/subfinder/releases`
    Download the `subfinder_X.Y.Z_windows_amd64.zip` file for the latest release.

2.  **Extract and Add to PATH**:
    *   Extract the contents of the `.zip` file to a directory (e.g., `C:\Tools\subfinder`).
    *   Add the path to this folder (e.g., `C:\Tools\subfinder`) to your system's PATH environment variable, similar to step 3 in Option 1.

### Running the Application

#### 1. Start the Backend

1.  Navigate to the `backend/` directory and activate your virtual environment.
2.  Run the FastAPI application:
    ```bash
    uvicorn app.main:app --reload
    ```
    The backend API will be available at `http://127.0.0.1:8000`.

#### 2. Start the Frontend

1.  Navigate to the `frontend/` directory.
2.  Start the development server:
    ```bash
    npm run dev
    ```
    The frontend application will typically open in your browser at `http://localhost:5173`.
