import React, { useState } from 'react';
import { useMutation } from '@tanstack/react-query';
import { classifyFIR, submitFeedback } from '../../services/api';

const Demo: React.FC = () => {
  const [text, setText] = useState('');
  const [showFeedback, setShowFeedback] = useState(false);
  const [correctedCrimeType, setCorrectedCrimeType] = useState('');
  const [feedbackComment, setFeedbackComment] = useState('');
  const [sampleTexts] = useState([
    {
      label: 'Malayalam FIR',
      text: 'ഒരു ഇരുചക്രവാഹനത്തിൽ സഞ്ചരിച്ച രണ്ട് അജ്ഞാതൻ എറണാകുളം ജില്ലയിൽ എന്റെ ബാഗ് മോഷണം ചെയ്തു',
      language: 'Malayalam'
    },
    {
      label: 'English FIR',
      text: 'A theft occurred at my residence in Thiruvananthapuram where unknown persons stole valuable items',
      language: 'English'
    },
    {
      label: 'Assault Case',
      text: 'എന്നെ രണ്ട് പേർ ആക്രമിച്ച് മുറിവേൽപ്പിച്ചു. ഇത് കൊച്ചിയിൽ സംഭവിച്ചു',
      language: 'Malayalam'
    }
  ]);

  const classificationMutation = useMutation({
    mutationFn: classifyFIR,
    onError: (error: any) => {
      console.error('Classification error:', error);
      // Show more specific error messages
      if (error.message.includes('Failed to fetch')) {
        alert('Backend server is not running. Please start the backend server first.');
      } else if (error.message.includes('401')) {
        alert('Authentication required. Please log in.');
      } else {
        alert(`Classification failed: ${error.message}`);
      }
    }
  });

  const feedbackMutation = useMutation({
    mutationFn: submitFeedback,
    onSuccess: () => {
      alert('Thank you for your feedback! The system will learn from your correction.');
      setShowFeedback(false);
      setCorrectedCrimeType('');
      setFeedbackComment('');
    },
    onError: (error: any) => {
      alert(`Failed to submit feedback: ${error.message}`);
    }
  });

  const handleClassify = () => {
    if (text.trim()) {
      classificationMutation.mutate(text);
      setShowFeedback(false);
      setCorrectedCrimeType('');
      setFeedbackComment('');
    }
  };

  const handleSampleText = (sampleText: string) => {
    setText(sampleText);
  };

  const handleFeedbackSubmit = () => {
    if (!correctedCrimeType.trim()) {
      alert('Please enter the corrected crime type.');
      return;
    }

    if (!classificationMutation.data?.firId) {
      alert('No FIR ID available for feedback.');
      return;
    }

    feedbackMutation.mutate({
      firId: classificationMutation.data.firId,
      correctedCrimeType: correctedCrimeType.trim(),
      comment: feedbackComment.trim() || undefined
    });
  };

  const getConfidenceColor = (confidence: number) => {
    console.log('Confidence:', confidence);
    if (confidence >= 0.7) return 'success';
    if (confidence >= 0.4) return 'warning';
    return 'error';
  };

  const formatConfidence = (confidence: number) => {
    return `${(confidence * 100).toFixed(1)}%`;
  };

  const crimeTypeOptions = [
    'Theft',
    'Assault',
    'Fraud',
    'Drunk and Driving',
    'Domestic Violence',
    'Cyber Crime',
    'Drug Offense',
    'Property Damage',
    'Harassment',
    'Other'
  ];

  return (
    <section className="demo">
      <div className="container">
        <h2 className="demo-title">Live FIR Classification Demo</h2>

        <div className="demo-content">
          {/* Input Section */}
          <div className="demo-input-section">
            <div className="demo-card">
              <h3 className="demo-card-title">Enter FIR Text</h3>
              <p className="demo-card-description">
                Type or paste your FIR text in Malayalam or English. The system will automatically detect the language and classify the crime type.
              </p>

              <textarea
                className="demo-textarea"
                placeholder="Enter your FIR text here..."
                value={text}
                onChange={(e) => setText(e.target.value)}
                rows={6}
              />

              <button
                className="demo-button"
                onClick={handleClassify}
                disabled={!text.trim() || classificationMutation.isPending}
              >
                {classificationMutation.isPending ? (
                  <>
                    <span className="demo-spinner"></span>
                    Processing...
                  </>
                ) : (
                  <>
                    <span className="demo-icon">🔍</span>
                    Classify FIR
                  </>
                )}
              </button>

              {/* Sample Texts */}
              <div className="sample-texts">
                <h4 className="sample-texts-title">Try Sample Texts:</h4>
                <div className="sample-texts-grid">
                  {sampleTexts.map((sample, index) => (
                    <button
                      key={index}
                      className="sample-text-button"
                      onClick={() => handleSampleText(sample.text)}
                    >
                      <span className="sample-text-label">{sample.label}</span>
                      <span className="sample-text-language">{sample.language}</span>
                    </button>
                  ))}
                </div>
              </div>
            </div>
          </div>

          {/* Results Section */}
          <div className="demo-results-section">
            <div className="demo-card">
              <h3 className="demo-card-title">Classification Results</h3>
              
              {classificationMutation.isPending && (
                <div className="demo-loading">
                  <div className="demo-spinner-large"></div>
                  <p>Analyzing FIR text...</p>
                </div>
              )}

              {classificationMutation.error && (
                <div className="demo-error">
                  <span className="demo-error-icon">⚠️</span>
                  <p>Error: Failed to classify FIR. Please try again.</p>
                </div>
              )}

              {classificationMutation.data && (
                <div className="demo-results">
                  {console.log('Classification data:', classificationMutation.data)}
                  {/* Crime Type */}
                  <div className="result-item" style={{ 
                    backgroundColor: '#f8fafc', 
                    border: '2px solid #e2e8f0',
                    borderRadius: '12px',
                    padding: '2rem',
                    textAlign: 'center'
                  }}>
                    <h4 className="result-label">🎯 CRIME TYPE DETECTED</h4>
                    <div 
                      className={`crime-type-badge ${getConfidenceColor(classificationMutation.data.confidence)}`}
                      style={{ 
                        color: '#166534 !important',
                        backgroundColor: '#dcfce7 !important',
                        border: '2px solid #22c55e !important'
                      }}
                    >
                      {classificationMutation.data.predictedCrimeType || 'No crime type detected'}
                    </div>
                    {/* Test text to see if rendering works */}
                 
                   
                    <p className="confidence-text" style={{ fontSize: '1.1rem', fontWeight: '600' }}>
                      Confidence: {formatConfidence(classificationMutation.data.confidence)}
                    </p>
                    
                    {/* Feedback Section */}
                    <div style={{ marginTop: '1rem', padding: '1rem', backgroundColor: '#f8fafc', borderRadius: '8px' }}>
                      <h5 style={{ margin: '0 0 0.5rem 0', fontSize: '1rem', fontWeight: '600' }}>
                        Is this classification correct?
                      </h5>
                      
                      {!showFeedback ? (
                        <div style={{ display: 'flex', gap: '0.5rem' }}>
                          <button
                            onClick={() => setShowFeedback(true)}
                            style={{
                              padding: '0.5rem 1rem',
                              backgroundColor: '#ef4444',
                              color: 'white',
                              border: 'none',
                              borderRadius: '4px',
                              cursor: 'pointer',
                              fontSize: '0.875rem'
                            }}
                          >
                            ❌ Incorrect - Provide Correction
                          </button>
                          <button
                            onClick={() => alert('Thank you for confirming the classification!')}
                            style={{
                              padding: '0.5rem 1rem',
                              backgroundColor: '#22c55e',
                              color: 'white',
                              border: 'none',
                              borderRadius: '4px',
                              cursor: 'pointer',
                              fontSize: '0.875rem'
                            }}
                          >
                            ✅ Correct
                          </button>
                        </div>
                      ) : (
                        <div style={{ display: 'flex', flexDirection: 'column', gap: '1rem' }}>
                          <div>
                            <label style={{ display: 'block', marginBottom: '0.25rem', fontWeight: '500' }}>
                              Corrected Crime Type:
                            </label>
                            <select
                              value={correctedCrimeType}
                              onChange={(e) => setCorrectedCrimeType(e.target.value)}
                              aria-label="Select corrected crime type"
                              style={{
                                width: '100%',
                                padding: '0.5rem',
                                border: '1px solid #d1d5db',
                                borderRadius: '4px',
                                fontSize: '0.875rem'
                              }}
                            >
                              <option value="">Select correct crime type...</option>
                              {crimeTypeOptions.map((crimeType) => (
                                <option key={crimeType} value={crimeType}>
                                  {crimeType}
                                </option>
                              ))}
                            </select>
                          </div>
                          
                          <div>
                            <label style={{ display: 'block', marginBottom: '0.25rem', fontWeight: '500' }}>
                              Additional Comment (Optional):
                            </label>
                            <textarea
                              value={feedbackComment}
                              onChange={(e) => setFeedbackComment(e.target.value)}
                              placeholder="Any additional details or corrections..."
                              rows={3}
                              style={{
                                width: '100%',
                                padding: '0.5rem',
                                border: '1px solid #d1d5db',
                                borderRadius: '4px',
                                fontSize: '0.875rem',
                                resize: 'vertical'
                              }}
                            />
                          </div>
                          
                          <div style={{ display: 'flex', gap: '0.5rem' }}>
                            <button
                              onClick={handleFeedbackSubmit}
                              disabled={!correctedCrimeType.trim() || feedbackMutation.isPending}
                              style={{
                                padding: '0.5rem 1rem',
                                backgroundColor: '#3b82f6',
                                color: 'white',
                                border: 'none',
                                borderRadius: '4px',
                                cursor: 'pointer',
                                fontSize: '0.875rem',
                                opacity: !correctedCrimeType.trim() || feedbackMutation.isPending ? 0.6 : 1
                              }}
                            >
                              {feedbackMutation.isPending ? 'Submitting...' : 'Submit Feedback'}
                            </button>
                            <button
                              onClick={() => {
                                setShowFeedback(false);
                                setCorrectedCrimeType('');
                                setFeedbackComment('');
                              }}
                              style={{
                                padding: '0.5rem 1rem',
                                backgroundColor: '#6b7280',
                                color: 'white',
                                border: 'none',
                                borderRadius: '4px',
                                cursor: 'pointer',
                                fontSize: '0.875rem'
                              }}
                            >
                              Cancel
                            </button>
                          </div>
                        </div>
                      )}
                    </div>
                  </div>

                  {/* Language Info */}
                  <div className="result-item">
                    <h4 className="result-label">🌐 LANGUAGE INFORMATION</h4>
                    <div className="language-info">
                      <span className="language-badge" style={{ 
                        fontSize: '1.1rem', 
                        padding: '0.75rem 1.5rem',
                        fontWeight: '600'
                      }}>
                        {classificationMutation.data.originalLanguage}
                      </span>
                      {classificationMutation.data.translatedText && (
                        <span className="translation-badge" style={{ 
                          fontSize: '1rem', 
                          padding: '0.5rem 1rem',
                          fontWeight: '500'
                        }}>Translated to English</span>
                      )}
                    </div>
                  </div>

                  {/* Extracted Entities */}
                  {classificationMutation.data.entities && (
                    <div className="result-item">
                      <h4 className="result-label">🔍 EXTRACTED ENTITIES</h4>
                      <div className="entities-grid">
                        {classificationMutation.data.entities.location && (
                          <div className="entity-item">
                            <span className="entity-icon">📍</span>
                            <span className="entity-label">Location:</span>
                            <span className="entity-value">{classificationMutation.data.entities.location}</span>
                          </div>
                        )}
                        {classificationMutation.data.entities.date && (
                          <div className="entity-item">
                            <span className="entity-icon">📅</span>
                            <span className="entity-label">Date:</span>
                            <span className="entity-value">{classificationMutation.data.entities.date}</span>
                          </div>
                        )}
                        {classificationMutation.data.entities.person && classificationMutation.data.entities.person.length > 0 && (
                          <div className="entity-item">
                            <span className="entity-icon">👤</span>
                            <span className="entity-label">Person:</span>
                            <span className="entity-value">
                              {Array.isArray(classificationMutation.data.entities.person) 
                                ? classificationMutation.data.entities.person.join(', ')
                                : classificationMutation.data.entities.person}
                            </span>
                          </div>
                        )}
                      </div>
                    </div>
                  )}

                  {/* Processing Info */}
                  <div className="result-item">
                    <h4 className="result-label">⚙️ PROCESSING INFORMATION</h4>
                    <div className="processing-info">
                      <p>Processing Time: {(classificationMutation.data.processingTime * 1000).toFixed(2)}ms</p>
                      <div className="model-info">
                        <p><strong>Classification Model:</strong> {classificationMutation.data.modelInfo.classification_model}</p>
                        <p><strong>Translation Model:</strong> {classificationMutation.data.modelInfo.translation_model}</p>
                        <p><strong>NER Model:</strong> {classificationMutation.data.modelInfo.ner_model}</p>
                      </div>
                    </div>
                  </div>
                </div>
              )}
            </div>
          </div>
        </div>
      </div>
    </section>
  );
};

export default Demo; 