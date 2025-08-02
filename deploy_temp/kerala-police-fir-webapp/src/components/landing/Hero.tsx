import React from 'react';
import { Link } from 'react-router-dom';

const Hero: React.FC = () => {
  return (
    <section className="hero">
      <div className="hero-background">
        <div className="hero-pattern"></div>
      </div>
      
      <div className="container">
        <div className="hero-content">
          <div className="hero-text">
            <span className="hero-badge">AI-Powered</span>
            
            <h1 className="hero-title">
              Kerala Police
              <span className="hero-title-highlight">FIR Classification</span>
            </h1>

            <p className="hero-description">
              Advanced AI system for automatic classification of FIRs in Malayalam and English. 
              Real-time translation, entity extraction, and intelligent crime type prediction.
            </p>

            <div className="hero-buttons">
              <Link to="/demo" className="btn btn-primary">
                <span className="btn-icon">▶</span>
                Try Live Demo
              </Link>
              
              <Link to="/about" className="btn btn-secondary">
                Learn More
              </Link>
            </div>
          </div>

          <div className="hero-features">
            <div className="feature-grid">
              <div className="feature-card">
                <div className="feature-icon">🌐</div>
                <h3 className="feature-title">Bilingual Support</h3>
                <p className="feature-description">Malayalam & English</p>
              </div>

              <div className="feature-card">
                <div className="feature-icon">🧠</div>
                <h3 className="feature-title">AI Classification</h3>
                <p className="feature-description">Smart Crime Detection</p>
              </div>

              <div className="feature-card">
                <div className="feature-icon">⚡</div>
                <h3 className="feature-title">Real-time Processing</h3>
                <p className="feature-description">Instant Results</p>
              </div>

              <div className="feature-card">
                <div className="feature-icon">🔒</div>
                <h3 className="feature-title">Secure & Private</h3>
                <p className="feature-description">Data Protection</p>
              </div>
            </div>
          </div>
        </div>
      </div>
    </section>
  );
};

export default Hero; 