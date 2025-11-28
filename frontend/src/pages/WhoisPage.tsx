import { useState } from 'react';
import { getWhois } from '../services/api';
import type { WhoisData } from '../types';


export default function WhoisPage() {
  const [domain, setDomain] = useState('');
  const [isLoading, setIsLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [whoisData, setWhoisData] = useState<WhoisData | null>(null);

  const handleSubmit = async (e: React.FormEvent<HTMLFormElement>) => {
    e.preventDefault();
    if (!domain) {
      setError('Please enter a domain name.');
      return;
    }

    setIsLoading(true);
    setError(null);
    setWhoisData(null);

    try {
      const data = await getWhois(domain);
      setWhoisData(data);
    } catch (err: any) {
      setError(err.message || 'An unknown error occurred.');
    } finally {
      setIsLoading(false);
    }
  };
  
  // Helper to render a value that could be a string or an array of strings
  const renderValue = (value: any) => {
    if (Array.isArray(value)) {
      return (
        <ul className="list-disc list-inside">
          {value.map((item, index) => <li key={index}>{item}</li>)}
        </ul>
      );
    }
    if (value instanceof Date) {
      return value.toISOString();
    }
    return value.toString();
  };


  return (
    <div className="max-w-4xl mx-auto">
      <h1 className="text-2xl font-bold mb-4">WHOIS Lookup</h1>
      <p className="mb-6 text-gray-600">
        Enter a domain name to look up its public WHOIS registration data. 
        The availability and format of data can vary between registrars.
      </p>

      <form onSubmit={handleSubmit} className="flex items-center space-x-2 mb-6">
        <input
          type="text"
          value={domain}
          onChange={(e) => setDomain(e.target.value)}
          placeholder="e.g., example.com"
          className="flex-grow p-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-blue-500"
          disabled={isLoading}
        />
        <button
          type="submit"
          className="px-4 py-2 bg-blue-600 text-white rounded-md hover:bg-blue-700 disabled:bg-gray-400"
          disabled={isLoading}
        >
          {isLoading ? 'Searching...' : 'Search'}
        </button>
      </form>

      {error && (
        <div className="bg-red-100 border border-red-400 text-red-700 px-4 py-3 rounded-md mb-6">
          <p><span className="font-bold">Error:</span> {error}</p>
        </div>
      )}

      {whoisData && (
        <div className="bg-white shadow-md rounded-lg p-6">
          <h2 className="text-xl font-semibold mb-4 border-b pb-2">
            WHOIS Results for <span className="font-mono text-blue-700">{typeof whoisData.domain_name === 'string' ? whoisData.domain_name : whoisData.domain_name[0]}</span>
          </h2>
          <div className="grid grid-cols-1 md:grid-cols-2 gap-x-8 gap-y-4">
            {Object.entries(whoisData).map(([key, value]) => value && (
              <div key={key}>
                <h3 className="text-sm font-medium text-gray-500 capitalize">{key.replace(/_/g, ' ')}</h3>
                <div className="mt-1 text-gray-900">{renderValue(value)}</div>
              </div>
            ))}
          </div>
        </div>
      )}
    </div>
  );
}
