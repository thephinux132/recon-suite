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

// --- Breach Types ---

export interface Breach {
  name: string;
  title: string;
  domain: string;
  breach_date: string;
  pwn_count: number;
  description: string;
  data_classes: string[];
}