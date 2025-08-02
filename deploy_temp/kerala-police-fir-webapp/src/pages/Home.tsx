import React from 'react';
import Hero from '../components/landing/Hero';
import Features from '../components/landing/Features';

const Home: React.FC = () => {
  console.log('Home component rendering...');
  
  return (
    <div style={{ backgroundColor: '#f8fafc', minHeight: '100vh' }}>
      <div style={{ padding: '2rem', textAlign: 'center', backgroundColor: '#1e40af', color: 'white' }}>
        <h1>Kerala Police FIR Classification System</h1>
        <p>Phase 1</p>
      </div>
      <Hero />
      <Features />
    </div>
  );
};

export default Home; 