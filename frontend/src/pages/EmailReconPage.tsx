import React, { useState } from 'react';
import type { Breach } from '../types'; // Assuming types.ts will be updated with the Breach type
import { checkEmailBreaches } from '../services/api';

const EmailReconPage: React.FC = () => {
    const [email, setEmail] = useState('');
    const [breaches, setBreaches] = useState<Breach[] | null>(null);
    const [isLoading, setIsLoading] = useState(false);
    const [error, setError] = useState<string | null>(null);

    const handleSearch = async () => {
        if (!email) {
            setError('Please enter an email address.');
            return;
        }
        setIsLoading(true);
        setError(null);
        setBreaches(null);

        try {
            const results = await checkEmailBreaches(email);
            setBreaches(results);
        } catch (err: any) {
            console.error('Error fetching breach data:', err);
            setError(err.message || 'An unknown error occurred.');
        } finally {
            setIsLoading(false);
        }
    };

    return (
        <div className="container mx-auto p-4">
            <h1 className="text-2xl font-bold mb-4">Email Breach Check</h1>
            
            {/* ETHICAL USE REMINDER */}
            <div className="bg-yellow-100 border-l-4 border-yellow-500 text-yellow-700 p-4 mb-6" role="alert">
                <p className="font-bold">Educational Use Only</p>
                <p>This tool is for educational purposes. Only use it on email addresses you own or have explicit permission to investigate.</p>
            </div>

            <div className="flex gap-2 mb-4">
                <input
                    type="email"
                    value={email}
                    onChange={(e) => setEmail(e.target.value)}
                    placeholder="Enter an email address"
                    className="flex-grow p-2 border rounded-md focus:ring-blue-500 focus:border-blue-500"
                    disabled={isLoading}
                />
                <button
                    onClick={handleSearch}
                    disabled={isLoading}
                    className="px-4 py-2 bg-blue-600 text-white rounded-md hover:bg-blue-700 disabled:bg-gray-400"
                >
                    {isLoading ? 'Searching...' : 'Search'}
                </button>
            </div>

            {error && <div className="text-red-500">{error}</div>}

            {breaches && (
                <div className="mt-6">
                    {breaches.length > 0 ? (
                        <div>
                            <h2 className="text-xl font-semibold mb-2 text-red-600">Found in {breaches.length} Breaches</h2>
                            <div className="space-y-4">
                                {breaches.map((breach) => (
                                    <div key={breach.name} className="p-4 border rounded-lg shadow-sm">
                                        <h3 className="font-bold text-lg">{breach.title}</h3>
                                        <p className="text-sm text-gray-600"><strong>Breach Date:</strong> {breach.breach_date}</p>
                                        <p className="text-sm text-gray-600"><strong>Domain:</strong> {breach.domain}</p>
                                        <p className="text-sm text-gray-600"><strong>Pwn Count:</strong> {breach.pwn_count.toLocaleString()}</p>
                                        <p className="mt-2" dangerouslySetInnerHTML={{ __html: breach.description }} />
                                        <div className="mt-2">
                                            <strong className="text-sm">Compromised Data:</strong>
                                            <div className="flex flex-wrap gap-2 mt-1">
                                                {breach.data_classes.map(dc => (
                                                    <span key={dc} className="bg-gray-200 text-gray-800 text-xs font-medium mr-2 px-2.5 py-0.5 rounded-full">
                                                        {dc}
                                                    </span>
                                                ))}
                                            </div>
                                        </div>
                                    </div>
                                ))}
                            </div>
                        </div>
                    ) : (
                        <div className="text-green-600 font-semibold">
                            <h2 className="text-xl">Good news — no breaches found for this email.</h2>
                        </div>
                    )}
                </div>
            )}
        </div>
    );
};

export default EmailReconPage;
