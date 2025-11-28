import React, { useState } from 'react';
import { 
  generateDorkingQueries, 
  searchDorking, 
  analyzeDorkingResults 
} from '../services/api';
import type { DorkingResult } from '../types';
import ReactMarkdown from 'react-markdown';
import remarkGfm from 'remark-gfm'; // Plugin for GitHub Flavored Markdown

const DorkingPage: React.FC = () => {
  // State for manual search
  const [query, setQuery] = useState<string>('');
  const [results, setResults] = useState<DorkingResult[]>([]);
  const [isLoading, setIsLoading] = useState<boolean>(false);
  const [error, setError] = useState<string | null>(null);

  // State for LLM Dork Generation
  const [domain, setDomain] = useState<string>('');
  const [generatedDorks, setGeneratedDorks] = useState<string>('');
  const [isGenerating, setIsGenerating] = useState<boolean>(false);
  const [generationError, setGenerationError] = useState<string | null>(null);

  // --- New state for the LLM Dork Analysis ---
  const [analysisResult, setAnalysisResult] = useState<string>('');
  const [isAnalyzing, setIsAnalyzing] = useState<boolean>(false);
  const [analysisError, setAnalysisError] = useState<string | null>(null);

  const handleSearchSubmit = async (event: React.FormEvent<HTMLFormElement>) => {
    event.preventDefault();
    if (!query.trim()) {
      setError('Query cannot be empty.');
      return;
    }
    setIsLoading(true);
    setError(null);
    setResults([]);
    try {
      const response = await searchDorking(query);
      setResults(response.results);
    } catch (err) {
      setError(err instanceof Error ? err.message : 'An unknown error occurred.');
    } finally {
      setIsLoading(false);
    }
  };

  const handleGenerateDorks = async (event: React.FormEvent<HTMLFormElement>) => {
    event.preventDefault();
    if (!domain.trim()) {
      setGenerationError('Domain cannot be empty.');
      return;
    }
    setIsGenerating(true);
    setGenerationError(null);
    setGeneratedDorks('');
    try {
      const response = await generateDorkingQueries(domain);
      setGeneratedDorks(response.dorks);
    } catch (err) {
      setGenerationError(err instanceof Error ? err.message : 'An unknown error occurred.');
    } finally {
      setIsGenerating(false);
    }
  };

  // --- New handler for analyzing dork results ---
  const handleAnalyze = async () => {
    if (!query.trim()) {
      setAnalysisError('Query cannot be empty to perform an analysis.');
      return;
    }
    setIsAnalyzing(true);
    setAnalysisError(null);
    setAnalysisResult('');
    try {
      const response = await analyzeDorkingResults(query);
      setAnalysisResult(response.analysis);
    } catch (err) {
      setAnalysisError(err instanceof Error ? err.message : 'An unknown error occurred.');
    } finally {
      setIsAnalyzing(false);
    }
  };

  return (
    <div className="dorking-container">
      <h1>LLM-Powered Dorking Station</h1>
      
      <div className="generation-section">
        <h2>Generate Dorking Queries</h2>
        <p>Enter a domain and the LLM will suggest dorks for you.</p>
        <form onSubmit={handleGenerateDorks} className="dorking-form">
          <input
            type="text"
            value={domain}
            onChange={(e) => setDomain(e.target.value)}
            placeholder="e.g., example.com"
            className="dorking-input"
            disabled={isGenerating}
          />
          <button type="submit" className="dorking-button" disabled={isGenerating}>
            {isGenerating ? 'Generating...' : 'Generate Dorks'}
          </button>
        </form>
        <div className="results-container">
          {isGenerating && <div className="loading-spinner">LLM is thinking...</div>}
          {generationError && <div className="error-message">Error: {generationError}</div>}
          {generatedDorks && (
            <div className="generated-dorks p-4 bg-gray-100 rounded-md max-h-96 overflow-y-auto overflow-x-hidden whitespace-pre-wrap break-words">
              <ReactMarkdown remarkPlugins={[remarkGfm]}>{generatedDorks}</ReactMarkdown>
            </div>
          )}
        </div>
      </div>

      <hr />

      <div className="search-section">
        <h2>Manual Dorking Search & Analysis</h2>
        <form onSubmit={handleSearchSubmit} className="dorking-form">
          <input
            type="text"
            value={query}
            onChange={(e) => setQuery(e.target.value)}
            placeholder="e.g., intitle:index.of 'parent directory'"
            className="dorking-input"
            disabled={isLoading || isAnalyzing}
          />
          <button type="submit" className="dorking-button" disabled={isLoading || isAnalyzing}>
            {isLoading ? 'Searching...' : 'Search'}
          </button>
          {/* Analyze Button - Now correctly placed */}
          <button type="button" onClick={handleAnalyze} className="dorking-button" disabled={isLoading || isAnalyzing}>
            {isAnalyzing ? 'Analyzing...' : 'Analyze'}
          </button>
        </form>
      </div>

      {/* --- New Analysis Results Display --- */}
      <div className="results-container">
        {isAnalyzing && <div className="loading-spinner">LLM is analyzing results...</div>}
        {analysisError && <div className="error-message">Error: {analysisError}</div>}
        {analysisResult && (
          <div className="generated-dorks p-4 bg-gray-100 rounded-md max-h-96 overflow-y-auto overflow-x-hidden whitespace-pre-wrap break-words">
            <h3>LLM Analysis:</h3>
            <ReactMarkdown remarkPlugins={[remarkGfm]}>{analysisResult}</ReactMarkdown>
          </div>
        )}
      </div>

      <div className="results-container">
        {isLoading && <div className="loading-spinner">Loading results...</div>}
        {error && <div className="error-message">Error: {error}</div>}
        {!isLoading && !error && results.length > 0 && (
          <ul className="results-list">
            {results.map((result, index) => (
              <li key={index} className="result-item">
                <h3 className="result-title">
                  <a href={result.link} target="_blank" rel="noopener noreferrer">
                    {result.title}
                  </a>
                </h3>
                <p className="result-link">{result.link}</p>
                <p className="result-snippet">{result.snippet}</p>
              </li>
            ))}
          </ul>
        )}
      </div>
    </div>
  );
};

export default DorkingPage;

