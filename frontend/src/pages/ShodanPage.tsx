import { useState } from 'react';
import { searchShodan } from '../services/api';
import type { ShodanHostData, ShodanSearchResponse } from '../types';
export default function ShodanPage() {
  const [query, setQuery] = useState('');
  const [isLoading, setIsLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [shodanResults, setShodanResults] = useState<ShodanSearchResponse | null>(null);

  const handleSubmit = async (e: React.FormEvent<HTMLFormElement>) => {
    e.preventDefault();
    if (!query.trim()) {
      setError('Please enter a search query.');
      return;
    }

    setIsLoading(true);
    setError(null);
    setShodanResults(null);

    try {
      const data = await searchShodan(query);
      setShodanResults(data);
    } catch (err: any) {
      setError(err.message || 'An unknown error occurred.');
    } finally {
      setIsLoading(false);
    }
  };

  return (
    <div className="max-w-6xl mx-auto">
      <h1 className="text-2xl font-bold mb-4">Shodan Search</h1>
      <p className="mb-6 text-gray-600">
        Search Shodan for devices and services connected to the Internet.
        Use Shodan's query syntax (e.g., <code className="bg-gray-200 p-1 rounded">apache country:US</code>, <code className="bg-gray-200 p-1 rounded">port:22</code>, <code className="bg-gray-200 p-1 rounded">nginx version:1.10.3</code>).
      </p>

      <form onSubmit={handleSubmit} className="flex items-center space-x-2 mb-6">
        <input
          type="text"
          value={query}
          onChange={(e) => setQuery(e.target.value)}
          placeholder="e.g., 'nginx country:DE port:8080'"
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

      {shodanResults && (
        <div className="bg-white shadow-md rounded-lg p-6">
          <h2 className="text-xl font-semibold mb-4 border-b pb-2">
            Results Found: {shodanResults.total}
          </h2>
          {shodanResults.matches.length > 0 ? (
            <div className="space-y-6">
              {shodanResults.matches.map((host, index) => (
                <div key={index} className="border border-gray-200 rounded-md p-4 bg-gray-50">
                  <h3 className="text-lg font-semibold text-blue-700 mb-2">{host.ip_str}:{host.port}</h3>
                  <div className="grid grid-cols-1 md:grid-cols-2 gap-x-8 gap-y-2 text-sm">
                    {host.hostnames.length > 0 && (
                      <div>
                        <span className="font-medium text-gray-700">Hostnames:</span>{' '}
                        {host.hostnames.join(', ')}
                      </div>
                    )}
                    {host.org && (
                      <div>
                        <span className="font-medium text-gray-700">Organization:</span>{' '}
                        {host.org}
                      </div>
                    )}
                    {host.os && (
                      <div>
                        <span className="font-medium text-gray-700">Operating System:</span>{' '}
                        {host.os}
                      </div>
                    )}
                    {host.timestamp && (
                      <div>
                        <span className="font-medium text-gray-700">Last Seen:</span>{' '}
                        {new Date(host.timestamp).toLocaleString()}
                      </div>
                    )}
                    <div className="col-span-1 md:col-span-2">
                      <span className="font-medium text-gray-700">Banner:</span>{' '}
                      <pre className="bg-gray-100 p-2 rounded-md text-xs whitespace-pre-wrap">{host.data}</pre>
                    </div>
                  </div>
                </div>
              ))}
            </div>
          ) : (
            <p className="text-gray-500">No matches found for your query.</p>
          )}
        </div>
      )}
    </div>
  );
}
