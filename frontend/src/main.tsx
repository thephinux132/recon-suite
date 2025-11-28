import { StrictMode } from 'react'
import { createRoot } from 'react-dom/client'
import { BrowserRouter, Routes, Route } from 'react-router-dom';
import './index.css'
import App from './App.tsx'
import HomePage from './pages/HomePage.tsx';
import DorkingPage from './pages/DorkingPage.tsx';
import WhoisPage from './pages/WhoisPage.tsx';
import ShodanPage from './pages/ShodanPage.tsx';


createRoot(document.getElementById('root')!).render(
  <StrictMode>
    <BrowserRouter>
      <Routes>
        <Route path="/" element={<App />}>
          <Route index element={<HomePage />} />
          <Route path="dorking" element={<DorkingPage />} />
          <Route path="whois" element={<WhoisPage />} />
          <Route path="shodan" element={<ShodanPage />} />
        </Route>
      </Routes>
    </BrowserRouter>
  </StrictMode>,
)
