import { NavLink, Outlet } from 'react-router-dom';
import './App.css';

function App() {
  const getLinkClass = ({ isActive }: { isActive: boolean }) =>
    `block px-4 py-2 rounded-md ${isActive ? 'bg-blue-700 text-white' : 'text-gray-300 hover:bg-gray-700 hover:text-white'}`;

  return (
    <div className="flex h-screen bg-gray-100">
      {/* Sidebar Navigation */}
      <div className="w-64 bg-gray-800 text-white flex flex-col">
        <div className="px-4 py-6">
          <h1 className="text-xl font-bold">Recon Suite</h1>
        </div>
        <nav className="flex-grow px-2">
          <ul className="space-y-2">
            <li>
              <NavLink to="/" className={getLinkClass}>
                Home
              </NavLink>
            </li>
            <li>
              <NavLink to="/dorking" className={getLinkClass}>
                Dorking
              </NavLink>
            </li>
            <li>
              <NavLink to="/whois" className={getLinkClass}>
                WHOIS
              </NavLink>
            </li>
            <li>
              <NavLink to="/shodan" className={getLinkClass}>
                Shodan
              </NavLink>
            </li>
          </ul>
        </nav>
      </div>

      {/* Main Content */}
      <main className="flex-1 p-6 overflow-auto">
        <Outlet />
      </main>
    </div>
  );
}

export default App;
