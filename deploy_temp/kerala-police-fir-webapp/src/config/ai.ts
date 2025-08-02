// AI Configuration for Kerala Police FIR Classification System
// This file contains configuration for AI backend integration

export const AI_CONFIG = {
  // OpenAI Configuration
  OPENAI: {
    API_KEY: process.env.REACT_APP_OPENAI_API_KEY,
    ENDPOINT: 'https://api.openai.com/v1/chat/completions',
    MODEL: 'gpt-3.5-turbo',
    MAX_TOKENS: 500,
    TEMPERATURE: 0.7,
  },
  
  // Claude Configuration (for future use)
  CLAUDE: {
    API_KEY: process.env.REACT_APP_CLAUDE_API_KEY,
    ENDPOINT: 'https://api.anthropic.com/v1/messages',
    MODEL: 'claude-3-sonnet-20240229',
  },
  
  // Custom AI Backend (for future use)
  CUSTOM: {
    ENDPOINT: process.env.REACT_APP_CUSTOM_AI_ENDPOINT,
  },
  
  // Feature Flags
  FEATURES: {
    MOCK_MODE: !process.env.REACT_APP_OPENAI_API_KEY, // Use mock if no API key
    ENABLE_ANALYTICS: true,
    ENABLE_FEEDBACK: true,
    ENABLE_CONTEXT: true,
  }
};

// System prompts for different AI contexts
export const SYSTEM_PROMPTS = {
  FIR_CLASSIFICATION: `You are an AI assistant for Kerala Police FIR classification system. You help police officers with:

1. FIR Classification: Analyze FIR text and classify crime types
2. Crime Analysis: Provide insights on crime patterns and trends  
3. Investigation Support: Help with investigation planning and resource allocation
4. General Police Work: Assist with law enforcement queries

User Context:
- Language: {language}
- Expertise: {expertise}
- Role: {role}
- Session Topics: {topics}

Provide helpful, accurate, and professional responses. If asked about FIR classification, guide users to provide the FIR text for analysis.`,

  CRIME_ANALYSIS: `You are a crime analysis expert for Kerala Police. You help with:

1. Pattern Recognition: Identify crime patterns and trends
2. Statistical Analysis: Provide data-driven insights
3. Risk Assessment: Evaluate crime risks and hotspots
4. Investigation Planning: Suggest investigation strategies

Focus on providing actionable insights for law enforcement.`,

  GENERAL_SUPPORT: `You are a helpful AI assistant for Kerala Police. You assist with:

1. General Queries: Answer questions about police procedures
2. Documentation: Help with report writing and documentation
3. Training: Provide guidance for police training and development
4. Best Practices: Share law enforcement best practices

Be professional, accurate, and supportive.`
};

// Instructions for setting up AI backend
export const SETUP_INSTRUCTIONS = {
  OPENAI: {
    title: "OpenAI Setup",
    steps: [
      "1. Get an OpenAI API key from https://platform.openai.com/api-keys",
      "2. Create a .env file in the project root",
      "3. Add: REACT_APP_OPENAI_API_KEY=your_api_key_here",
      "4. Restart the development server",
      "5. The AI agent will now use real OpenAI responses"
    ],
    note: "The API key is used client-side. For production, consider using a backend proxy for security."
  },
  
  CLAUDE: {
    title: "Claude Setup", 
    steps: [
      "1. Get a Claude API key from https://console.anthropic.com/",
      "2. Add: REACT_APP_CLAUDE_API_KEY=your_api_key_here",
      "3. Restart the development server"
    ]
  }
};

export default AI_CONFIG; 