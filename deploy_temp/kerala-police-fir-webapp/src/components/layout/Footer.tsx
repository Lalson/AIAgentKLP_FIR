import React from 'react';

const Footer: React.FC = () => {
  return (
    <footer className="footer">
      <div className="container">
        <div className="footer-content">
          {/* Brand Section */}
          <div className="footer-section">
            <h3 className="footer-title">Kerala Police FIR</h3>
            <p className="footer-description">
              Advanced AI-powered FIR classification system for Kerala Police. 
              Supporting Malayalam and English languages with real-time translation 
              and entity extraction capabilities.
            </p>
            <div className="social-links">
              <button className="social-link">📘</button>
              <button className="social-link">🐦</button>
              <button className="social-link">💼</button>
            </div>
          </div>

          {/* Quick Links */}
          <div className="footer-section">
            <h3 className="footer-title">Quick Links</h3>
            <div className="footer-links">
              <a href="/" className="footer-link">Home</a>
              <a href="/demo" className="footer-link">Live Demo</a>
              <a href="/dashboard" className="footer-link">Dashboard</a>
              <a href="/search" className="footer-link">Search</a>
              <a href="/analytics" className="footer-link">Analytics</a>
              <a href="/about" className="footer-link">About</a>
            </div>
          </div>

          {/* Contact Information */}
          <div className="footer-section">
            <h3 className="footer-title">Contact Us</h3>
            <div className="contact-info">
              <div className="contact-item">
                <span className="contact-icon">📍</span>
                <span>Enqufy Connect Private Limited, Kerala</span>
              </div>
              <div className="contact-item">
                <span className="contact-icon">📞</span>
                <span>+91 8547531036</span>
              </div>
              <div className="contact-item">
                <span className="contact-icon">✉️</span>
                <span>info@enqufy.com</span>
              </div>

              <div className="contact-item">
                <span className="contact-icon">🌐</span>
                <span>www.enqufy.com</span>
              </div>
            </div>
          </div>
        </div>

        <div className="footer-divider"></div>

        <div className="footer-bottom">
          <div className="footer-bottom-content">
            <p className="copyright">
              © 2024 Kerala Police FIR Classification System. All rights reserved.
            </p>
            <div className="footer-bottom-links">
              <a href="/privacy" className="footer-bottom-link">Privacy Policy</a>
              <a href="/terms" className="footer-bottom-link">Terms of Service</a>
              <a href="/help" className="footer-bottom-link">Help & Support</a>
            </div>
          </div>
        </div>
      </div>
    </footer>
  );
};

export default Footer; 