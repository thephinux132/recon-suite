import React from 'react';

const HomePage: React.FC = () => {
    return (
        <div className="p-4">
            <h1 className="text-2xl font-bold">Welcome to the Recon Suite</h1>
            <p className="mt-2">
                This is an educational application for learning about Open-Source Intelligence (OSINT) techniques.
            </p>
            <p className="mt-2">
                Use the navigation panel on the left to select a tool.
            </p>
            <div className="mt-6 bg-blue-100 border-l-4 border-blue-500 text-blue-700 p-4">
                <p className="font-bold">Getting Started</p>
                <ul className="list-disc list-inside mt-2">
                    <li><strong>Dorking:</strong> Use advanced search operators to find information on search engines.</li>
                    <li><strong>Email Breach Check:</strong> Check if an email has appeared in known data breaches.</li>
                </ul>
            </div>
        </div>
    );
};

export default HomePage;
