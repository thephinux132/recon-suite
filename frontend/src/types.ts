/**
 * This file contains shared TypeScript types and interfaces that are used
 * across the application, particularly for defining the shape of API responses.
 */

// --- Dorking Types ---

export interface DorkingResult {
  title: string;
  link: string;
  snippet: string;
}

export interface DorkingResponse {
  results: DorkingResult[];
}

export interface DorkingGenerateResponse {
  dorks: string;
}

export interface DorkingAnalysisResponse {

  analysis: string;

}



// --- WHOIS Types ---



export interface WhoisData {

  domain_name: string | string[];

  registrar: string;

  creation_date: string | string[] | Date | Date[];

  expiration_date: string | string[] | Date | Date[];

  name_servers: string[];

  status: string;

  emails: string | string[];

    [key: string]: any; // Allow other properties since WHOIS data is not standardized

  }

  

  // --- Shodan Types ---

  

  export interface ShodanHostData {

    ip_str: string;

    port: number;

    hostnames: string[];

    org?: string;

    os?: string;

    data: string;

    timestamp?: string;

    _shodan_raw: Record<string, any>;

  }

  

  export interface ShodanSearchResponse {

    total: number;

    matches: ShodanHostData[];

  }

  
