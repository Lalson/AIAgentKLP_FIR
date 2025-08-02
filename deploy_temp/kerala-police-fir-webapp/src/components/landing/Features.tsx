import React from 'react';

const Features: React.FC = () => {
  const features = [
    {
      icon: '🌐',
      title: 'Bilingual Support',
      description: 'Automatic language detection and translation between Malayalam and English. Seamless processing of FIRs in both languages.',
      color: '#dbeafe'
    },
    {
      icon: '🧠',
      title: 'AI Classification',
      description: 'Advanced machine learning models for accurate crime type classification with confidence scoring and entity extraction.',
      color: '#fef3c7'
    },
    {
      icon: '⚡',
      title: 'Real-time Processing',
      description: 'Lightning-fast processing with results delivered in seconds. Optimized for high-volume FIR processing.',
      color: '#dcfce7'
    },
    {
      icon: '🔒',
      title: 'Secure & Private',
      description: 'Enterprise-grade security with data encryption, user authentication, and compliance with police data protection standards.',
      color: '#fef2f2'
    },
    {
      icon: '📊',
      title: 'Advanced Analytics',
      description: 'Comprehensive analytics dashboard with crime pattern analysis, location mapping, and trend identification.',
      color: '#e0e7ff'
    },
    {
      icon: '☁️',
      title: 'Cloud Integration',
      description: 'Seamless integration with existing police systems and cloud-based storage for easy access and collaboration.',
      color: '#f3e8ff'
    }
  ];

  const techStack = [
    'React 18',
    'FastAPI',
    'Firebase',
    'TensorFlow',
    'HuggingFace'
  ];

  return (
    <section className="features">
      <div className="container">
        <div className="features-header">
          <h2 className="features-title">Powerful Features</h2>
          <p className="features-subtitle">
            Our AI-powered FIR classification system provides comprehensive tools for efficient crime reporting and analysis
          </p>
        </div>

        <div className="features-grid">
          {features.map((feature, index) => (
            <div className="feature-card" key={index}>
              <div className="feature-icon-container" style={{ backgroundColor: feature.color }}>
                <span className="feature-icon">{feature.icon}</span>
              </div>
              <h3 className="feature-card-title">{feature.title}</h3>
              <p className="feature-card-description">{feature.description}</p>
            </div>
          ))}
        </div>

        <div className="tech-stack-section">
          <h3 className="tech-stack-title">Technology Stack</h3>
          <p className="tech-stack-description">
            Built with modern technologies for optimal performance and scalability
          </p>
          
          <div className="tech-stack-grid">
            {techStack.map((tech, index) => (
              <div className="tech-item" key={index}>
                <span className="tech-name">{tech}</span>
              </div>
            ))}
          </div>
        </div>
      </div>
    </section>
  );
};

export default Features; 