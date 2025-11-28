import type { 
  DorkingResponse, 
  Breach, 
  DorkingGenerateResponse, 
  DorkingAnalysisResponse 
} from '../types.ts';
const BASE_URL = import.meta.env.VITE_API_URL || 'http://127.0.0.1:8000';

/**
 * A wrapper for the native fetch API.
 * @param endpoint The API endpoint to call (e.g., '/api/v1/users').
 * @param options The standard fetch options (method, headers, body, etc.).
 * @returns The JSON response from the API.
 * @throws An error if the network response is not ok.
 */
async function apiService<T>(endpoint: string, options: RequestInit = {}): Promise<T> {
  const url = `${BASE_URL}${endpoint}`;

  // Default headers for JSON communication
  const defaultHeaders: HeadersInit = {
    'Content-Type': 'application/json',
    'Accept': 'application/json',
    ...options.headers,
  };

  const config: RequestInit = {
    ...options,
    headers: defaultHeaders,
  };

  try {
    const response = await fetch(url, config);

    if (!response.ok) {
      // Attempt to parse error response from the API, otherwise fall back to status text
      let errorMessage = `API Error: ${response.status} ${response.statusText}`;
      try {
        const errorData = await response.json();
        errorMessage = errorData.detail || errorMessage;
      } catch (e) {
        // Not a JSON error response, stick with the default message
      }
      throw new Error(errorMessage);
    }

    // Handle cases where the response body might be empty (e.g., a 204 No Content response)
    const contentType = response.headers.get('content-type');
    if (contentType && contentType.indexOf('application/json') !== -1) {
      return await response.json() as T;
    } else {
      return Promise.resolve({} as T);
    }

  } catch (error) {
    console.error('API service error:', error);
    throw error; // Re-throw the error to be handled by the calling component
  }
}

// --- Dorking Endpoints ---

export async function generateDorkingQueries(domain: string): Promise<DorkingGenerateResponse> {
  return apiService<DorkingGenerateResponse>('/api/v1/osint/dorking/generate-queries', {
    method: 'POST',
    body: JSON.stringify({ domain }),
  });
}

export async function searchDorking(query: string): Promise<DorkingResponse> {
  return apiService<DorkingResponse>('/api/v1/osint/dorking/search', {
    method: 'POST',
    body: JSON.stringify({ query }),
  });
}

export async function analyzeDorkingResults(query: string): Promise<DorkingAnalysisResponse> {
  return apiService<DorkingAnalysisResponse>('/api/v1/osint/dorking/analyze', {
    method: 'POST',
    body: JSON.stringify({ query }),
  });
}


// --- Email Breach Endpoints ---

/**
 * Checks an email address for public data breaches using the HIBP service.
 * @param email The email address to check.
 * @returns A promise that resolves to a list of breaches.
 */
export async function checkEmailBreaches(email: string): Promise<Breach[]> {
  const encodedEmail = encodeURIComponent(email);
  return apiService<Breach[]>(`/api/v1/osint/email/breaches/${encodedEmail}`, {
    method: 'GET',
  });
}

