import React, { useState } from 'react';

const Contact: React.FC = () => {
  const [formData, setFormData] = useState({
    name: '',
    email: '',
    subject: '',
    message: ''
  });

  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault();
    // Handle form submission
    console.log('Form submitted:', formData);
  };

  const handleChange = (e: React.ChangeEvent<HTMLInputElement | HTMLTextAreaElement>) => {
    setFormData({
      ...formData,
      [e.target.name]: e.target.value
    });
  };

  const faqs = [
    {
      question: 'How accurate is the AI classification?',
      answer: 'Our AI model achieves over 85% accuracy in crime type classification and continuously improves with feedback.'
    },
    {
      question: 'Is my data secure?',
      answer: 'Yes, all data is encrypted and stored securely. We comply with police data protection standards.'
    },
    {
      question: 'Can I use the system offline?',
      answer: 'The system requires internet connection for AI processing, but you can prepare FIRs offline.'
    },
    {
      question: 'How do I get technical support?',
      answer: 'Contact our support team via email or phone during business hours for immediate assistance.'
    }
  ];

  return (
    <section className="contact">
      <div className="container">
        <div className="contact-header">
          <h2 className="contact-title">Get in Touch</h2>
          <p className="contact-subtitle">
            Have questions about our FIR classification system? Contact our support team for assistance.
          </p>
        </div>

        <div className="contact-content">
          {/* Contact Information */}
          <div className="contact-info-section">
            <div className="contact-card">
              <h3 className="contact-card-title">Contact Information</h3>
              
              <div className="contact-items">
                <div className="contact-item">
                  <span className="contact-item-icon">📍</span>
                  <div className="contact-item-content">
                    <h4 className="contact-item-title">Enqufy Connect Pvt Ltd</h4>
                    <p className="contact-item-subtitle">Kerala, India</p>
                  </div>
                </div>

                <div className="contact-item">
                  <span className="contact-item-icon">📞</span>
                  <div className="contact-item-content">
                    <h4 className="contact-item-title">+91 8547531036</h4>
                    <p className="contact-item-subtitle">Monday - Friday, 9:00 AM - 6:00 PM</p>
                  </div>
                </div>

                <div className="contact-item">
                  <span className="contact-item-icon">✉️</span>
                  <div className="contact-item-content">
                    <h4 className="contact-item-title">info@enqufy.com</h4>
                    <p className="contact-item-subtitle">Technical support and inquiries</p>
                  </div>
                </div>
              </div>
            </div>
          </div>

          {/* Contact Form */}
          <div className="contact-form-section">
            <div className="contact-card">
              <h3 className="contact-card-title">Send us a Message</h3>
              
              <form className="contact-form" onSubmit={handleSubmit}>
                <div className="form-row">
                  <div className="form-group">
                    <label htmlFor="name" className="form-label">Name</label>
                    <input
                      type="text"
                      id="name"
                      name="name"
                      value={formData.name}
                      onChange={handleChange}
                      className="form-input"
                      required
                    />
                  </div>
                  <div className="form-group">
                    <label htmlFor="email" className="form-label">Email</label>
                    <input
                      type="email"
                      id="email"
                      name="email"
                      value={formData.email}
                      onChange={handleChange}
                      className="form-input"
                      required
                    />
                  </div>
                </div>

                <div className="form-group">
                  <label htmlFor="subject" className="form-label">Subject</label>
                  <input
                    type="text"
                    id="subject"
                    name="subject"
                    value={formData.subject}
                    onChange={handleChange}
                    className="form-input"
                    required
                  />
                </div>

                <div className="form-group">
                  <label htmlFor="message" className="form-label">Message</label>
                  <textarea
                    id="message"
                    name="message"
                    value={formData.message}
                    onChange={handleChange}
                    className="form-textarea"
                    rows={5}
                    required
                  />
                </div>

                <button type="submit" className="contact-submit-btn">
                  <span className="submit-icon">📤</span>
                  Send Message
                </button>
              </form>
            </div>
          </div>
        </div>

        {/* FAQ Section */}
        <div className="faq-section">
          <h3 className="faq-title">Frequently Asked Questions</h3>
          <div className="faq-grid">
            {faqs.map((faq, index) => (
              <div className="faq-item" key={index}>
                <h4 className="faq-question">{faq.question}</h4>
                <p className="faq-answer">{faq.answer}</p>
              </div>
            ))}
          </div>
        </div>
      </div>
    </section>
  );
};

export default Contact; 