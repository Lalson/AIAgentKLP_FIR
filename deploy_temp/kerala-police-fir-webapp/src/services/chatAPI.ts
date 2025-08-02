import { ChatRequest, ChatResponse } from '../utils/types';
import { AI_CONFIG, SYSTEM_PROMPTS } from '../config/ai';
import apiService from './api';

// Mock AI responses for different contexts (fallback)
const MOCK_RESPONSES = {
  greeting: [
    "Hello! I'm your AI assistant for Kerala Police FIR classification. How can I help you today?",
    "Welcome! I can assist you with FIR processing, crime analysis, and police work. What do you need?",
    "Hi there! I'm here to help with law enforcement tasks. What would you like to know?"
  ],
  fir_classification: [
    "I can help you classify FIRs. Please provide the FIR text and I'll analyze it for crime type, entities, and provide recommendations.",
    "For FIR classification, I'll need the text content. I can detect crime types, extract locations, dates, and person names.",
    "Let me help you classify that FIR. I'll analyze the text and provide a detailed breakdown of the crime type and key information."
  ],
  theft_case: [
    "I understand you're reporting a theft case. Let me help you with the FIR classification and investigation process. For a theft case, I'll need details like location, time, items stolen, and approximate value. This will help classify it as 'theft' under IPC Section 378.",
    "This appears to be a theft case. For proper FIR classification, I need to extract: 1) Location of theft, 2) Date and time, 3) Items stolen, 4) Approximate value, 5) Any witnesses. This will be classified as 'theft' under relevant IPC sections.",
    "I can help you with this theft case. Let me classify this as 'theft' and extract the key entities. For investigation, we'll need to gather CCTV footage, witness statements, and evidence from the crime scene."
  ],
  stolen_bag: [
    "I understand your bag was stolen. This is a theft case under IPC Section 378. Let me help you with the FIR process. I need to extract: Location (bus stand), Time (yesterday), Items stolen (bag contents), and Value. This will help with investigation and recovery.",
    "Your stolen bag case will be classified as 'theft'. For the FIR, I'll document: Location: Bus stand, Crime: Theft, Items: Bag with contents, Time: Yesterday. This helps police investigate and increases chances of recovery.",
    "This is a theft case involving your bag. I'll classify it as 'theft' and help you with the investigation process. The police will need details about the bag contents, value, and any identifying features to help track it down."
  ],
  investigation_help: [
    "For investigation of this theft case, I recommend: 1) Collect CCTV footage from bus stand, 2) Interview witnesses and bus stand staff, 3) Check nearby areas for discarded bag, 4) Monitor online marketplaces for stolen items, 5) Coordinate with transport police.",
    "To investigate this theft effectively: 1) Secure CCTV footage immediately, 2) Document all bag contents and value, 3) Interview potential witnesses, 4) Check local pawn shops and markets, 5) Use social media for awareness.",
    "Investigation strategy for your stolen bag: 1) Immediate CCTV review of bus stand, 2) Witness identification and interviews, 3) Bag description circulation to local shops, 4) Online monitoring for stolen items, 5) Regular follow-up with investigating officer."
  ],
  crime_analysis: [
    "I can analyze crime patterns and provide insights. What specific analysis do you need?",
    "For crime analysis, I can help with pattern recognition, trend analysis, and statistical insights.",
    "I'm equipped to analyze crime data and provide actionable insights for investigation."
  ],
  general_help: [
    "I can help with FIR classification, crime analysis, investigation support, and general police work queries.",
    "My capabilities include text analysis, entity extraction, pattern recognition, and providing recommendations.",
    "I'm here to assist with all aspects of police work, from FIR processing to investigation support."
  ],
  default: [
    "I understand your query. Let me help you with that.",
    "That's an interesting question. I'll do my best to assist you.",
    "I can help with that. Let me provide some guidance."
  ]
};

// Context-aware response selection (fallback)
const getContextualResponse = (message: string, context?: any): string => {
  const lowerMessage = message.toLowerCase();
  
  // Check if we're in an ongoing conversation about a specific case
  const previousMessages = context?.previousMessages || [];
  const conversationContext = previousMessages.map((m: any) => m.text).join(' ').toLowerCase();
  
  // First, check for stolen bag in the current message (more flexible detection)
  if ((lowerMessage.includes('stolen') && lowerMessage.includes('bag')) || 
      (lowerMessage.includes('stole') && lowerMessage.includes('bag')) ||
      ((lowerMessage.includes('stolen') && lowerMessage.includes('my')) && lowerMessage.includes('bag'))) {
    return MOCK_RESPONSES.stolen_bag[Math.floor(Math.random() * MOCK_RESPONSES.stolen_bag.length)];
  }
  
  // Then check conversation context for ongoing stolen bag case
  if ((conversationContext.includes('stolen') && conversationContext.includes('bag')) || 
      (conversationContext.includes('stole') && conversationContext.includes('bag'))) {
    // User is providing additional details
    if (lowerMessage.includes('rs') || lowerMessage.includes('rupees') || lowerMessage.includes('value') || lowerMessage.includes('amount')) {
      return "Thank you for providing the value details. I've updated the case information: Location: Thrissur bus stand, Time: 6 PM, Value: ₹1500. This will help with proper FIR classification and investigation. Do you have details about the bag contents or any witnesses?";
    }
    
    if (lowerMessage.includes('thrissur') || lowerMessage.includes('bus stand') || lowerMessage.includes('location')) {
      return "I've noted the location as Thrissur bus stand. This specific location will help police coordinate with local transport authorities and check CCTV footage. What time did this happen and what was the approximate value of items stolen?";
    }
    
    if (lowerMessage.includes('6') || lowerMessage.includes('pm') || lowerMessage.includes('evening') || lowerMessage.includes('time')) {
      return "I've recorded the time as 6 PM. This timing information is crucial for CCTV review and witness identification. The bus stand would have been busy at that time, increasing chances of finding witnesses. What was the approximate value of items in your bag?";
    }
    
    // Handle witness/suspect information
    if (lowerMessage.includes('feet') || lowerMessage.includes('tall') || lowerMessage.includes('guy') || lowerMessage.includes('running') || lowerMessage.includes('suspect')) {
      return "Excellent! I've recorded the suspect description: 6 feet tall male, seen running. This is crucial information for the investigation. The police will use this description along with CCTV footage to identify the suspect. What was the approximate value of items in your bag?";
    }
    
    // Handle bag contents
    if (lowerMessage.includes('pen') || lowerMessage.includes('atm') || lowerMessage.includes('card') || lowerMessage.includes('contents')) {
      return "I've documented the bag contents: Two pens, ATM card, total value ₹1500. This detailed information will help with the investigation and recovery. Do you have any other details about the incident or witnesses?";
    }
    
    // Handle completion of information
    if (lowerMessage.includes('no') && (lowerMessage.includes('other') || lowerMessage.includes('info') || lowerMessage.includes('details'))) {
      return "Perfect! I have all the necessary information for your stolen bag case. Here's what I've documented: Location: Thrissur bus stand, Time: 6 PM, Value: ₹1500, Contents: Two pens, ATM card, Suspect: 6 feet tall male running. Next steps: 1) File FIR at nearest police station, 2) Block your ATM card immediately, 3) Check CCTV footage at bus stand, 4) Provide this information to investigating officer. Would you like me to help you with the FIR filing process?";
    }
    
    // General follow-up for stolen bag case
    return "I understand you're providing additional details about your stolen bag case. I've updated the FIR information. For complete documentation, I still need: 1) Detailed list of bag contents, 2) Approximate total value, 3) Any identifying features of the bag, 4) Witness information if available. This will help with investigation and recovery.";
  }
  
  if (lowerMessage.includes('hello') || lowerMessage.includes('hi') || lowerMessage.includes('start')) {
    return MOCK_RESPONSES.greeting[Math.floor(Math.random() * MOCK_RESPONSES.greeting.length)];
  }
  
  // Theft case detection
  if (lowerMessage.includes('stolen') || lowerMessage.includes('theft') || lowerMessage.includes('robbed')) {
    return MOCK_RESPONSES.theft_case[Math.floor(Math.random() * MOCK_RESPONSES.theft_case.length)];
  }
  
  // Investigation help
  if (lowerMessage.includes('investigate') || lowerMessage.includes('investigation') || lowerMessage.includes('how to')) {
    return MOCK_RESPONSES.investigation_help[Math.floor(Math.random() * MOCK_RESPONSES.investigation_help.length)];
  }
  
  if (lowerMessage.includes('fir') || lowerMessage.includes('classify') || lowerMessage.includes('crime type')) {
    return MOCK_RESPONSES.fir_classification[Math.floor(Math.random() * MOCK_RESPONSES.fir_classification.length)];
  }
  
  if (lowerMessage.includes('analysis') || lowerMessage.includes('pattern') || lowerMessage.includes('trend')) {
    return MOCK_RESPONSES.crime_analysis[Math.floor(Math.random() * MOCK_RESPONSES.crime_analysis.length)];
  }
  
  if (lowerMessage.includes('help') || lowerMessage.includes('what can you do') || lowerMessage.includes('capabilities')) {
    return MOCK_RESPONSES.general_help[Math.floor(Math.random() * MOCK_RESPONSES.general_help.length)];
  }
  
  return MOCK_RESPONSES.default[Math.floor(Math.random() * MOCK_RESPONSES.default.length)];
};

// Generate contextual suggestions based on user input
const getSuggestions = (message: string, context?: any): string[] => {
  const lowerMessage = message.toLowerCase();
  
  // Check conversation context for stolen bag case
  const previousMessages = context?.previousMessages || [];
  const conversationContext = previousMessages.map((m: any) => m.text).join(' ').toLowerCase();
  
  // If we're in a stolen bag conversation, provide relevant suggestions
  if (conversationContext.includes('stolen') && conversationContext.includes('bag')) {
    if (lowerMessage.includes('rs') || lowerMessage.includes('value') || lowerMessage.includes('amount')) {
      return [
        "Provide bag contents details",
        "Describe bag appearance",
        "Mention any witnesses",
        "File FIR complaint"
      ];
    }
    
    if (lowerMessage.includes('thrissur') || lowerMessage.includes('location')) {
      return [
        "Provide exact time",
        "Mention bag value",
        "Describe bag contents",
        "Check CCTV footage"
      ];
    }
    
    if (lowerMessage.includes('6') || lowerMessage.includes('pm') || lowerMessage.includes('time')) {
      return [
        "Provide bag value",
        "List bag contents",
        "Describe bag features",
        "Mention witnesses"
      ];
    }
    
    if (lowerMessage.includes('feet') || lowerMessage.includes('tall') || lowerMessage.includes('guy') || lowerMessage.includes('running')) {
      return [
        "Provide bag value",
        "List bag contents",
        "Describe bag appearance",
        "File FIR complaint"
      ];
    }
    
    if (lowerMessage.includes('pen') || lowerMessage.includes('atm') || lowerMessage.includes('card')) {
      return [
        "Mention total value",
        "Describe bag appearance",
        "Mention witnesses",
        "File FIR complaint"
      ];
    }
    
    if (lowerMessage.includes('no') && (lowerMessage.includes('other') || lowerMessage.includes('info'))) {
      return [
        "File FIR complaint",
        "Block ATM card",
        "Check CCTV footage",
        "Contact investigating officer"
      ];
    }
    
    // General suggestions for stolen bag case
    return [
      "Provide bag contents",
      "Mention total value",
      "Describe bag appearance",
      "File FIR complaint"
    ];
  }
  
  if (lowerMessage.includes('fir') || lowerMessage.includes('classify') || lowerMessage.includes('crime')) {
    return [
      "Classify a new FIR",
      "Show classification accuracy",
      "Explain crime types",
      "Help with entity extraction"
    ];
  }
  
  if (lowerMessage.includes('analysis') || lowerMessage.includes('pattern') || lowerMessage.includes('trend')) {
    return [
      "Analyze crime trends",
      "Show statistics",
      "Generate reports",
      "Pattern recognition"
    ];
  }
  
  return [
    "Classify an FIR",
    "Show me crime statistics", 
    "Help with investigation",
    "Explain the process"
  ];
};

export const chatAPI = {
  // Send message to AI backend
  async sendMessage(request: ChatRequest): Promise<ChatResponse> {
    console.log('Chat API: Sending message:', request.message);
    
    // Check if backend API is available
    try {
      const healthCheck = await apiService.healthCheck();
      console.log('Backend API is available:', healthCheck);
      
      // Use real backend API for FIR classification
      if (request.message.toLowerCase().includes('fir') || 
          request.message.toLowerCase().includes('classify') ||
          request.message.toLowerCase().includes('crime') ||
          request.message.toLowerCase().includes('theft') ||
          request.message.toLowerCase().includes('stolen') ||
          request.message.toLowerCase().includes('assault') ||
          request.message.toLowerCase().includes('fraud')) {
        
        console.log('Using real backend API for FIR classification');
        const result = await apiService.classifyFIR(request.message);
        
        // Format the response for chat
        const response = `I've analyzed your FIR and here are the results:

**Crime Type:** ${result.predictedCrimeType}
**Confidence:** ${(result.confidence * 100).toFixed(1)}%
**Language:** ${result.originalLanguage}

**Extracted Information:**
${result.entities.location ? `📍 Location: ${result.entities.location}` : ''}
${result.entities.date ? `📅 Date: ${result.entities.date}` : ''}
${result.entities.person && result.entities.person.length > 0 ? `👤 Persons: ${result.entities.person.join(', ')}` : ''}

${result.translatedText ? `**Translation:** ${result.translatedText}` : ''}

**Processing Time:** ${result.processingTime.toFixed(2)}s

This information will help with proper FIR documentation and investigation planning.`;

        const suggestions = getSuggestions(request.message, request.context);
        
        return {
          text: response,
          sessionId: request.sessionId || `session_${Date.now()}`,
          suggestions,
          actions: [
            { label: "View Full Analysis" },
            { label: "Submit Feedback" },
            { label: "Search Similar Cases" }
          ]
        };
      }
    } catch (error) {
      console.warn('Backend API not available, falling back to mock responses:', error);
    }
    
    // Mock mode - simulate API delay and return contextual response
    if (AI_CONFIG.FEATURES.MOCK_MODE) {
      console.log('Using mock AI responses (no API key configured)');
      // Simulate processing delay
      await new Promise(resolve => setTimeout(resolve, 1000 + Math.random() * 2000));
      
      const response = getContextualResponse(request.message, request.context);
      const suggestions = getSuggestions(request.message, request.context);
      
      return {
        text: response,
        sessionId: request.sessionId || `session_${Date.now()}`,
        suggestions,
        actions: [
          { label: "Classify FIR" },
          { label: "Show Analytics" }
        ]
      };
    }
    
    // Real AI backend integration
    // OpenAI integration
    if (AI_CONFIG.OPENAI.API_KEY) {
      return this.sendToOpenAI(request);
    }
    
    // Claude integration  
    if (AI_CONFIG.CLAUDE.API_KEY) {
      return this.sendToClaude(request);
    }
    
    // Custom AI backend
    if (AI_CONFIG.CUSTOM.ENDPOINT) {
      return this.sendToCustomAI(request);
    }
    
    // Fallback to mock if no AI backend configured
    console.warn('No AI backend configured, falling back to mock responses');
    return this.sendMessage(request);
  },

  // OpenAI integration
  async sendToOpenAI(request: ChatRequest): Promise<ChatResponse> {
    try {
      // Build system prompt with user context
      const userPrefs = request.context?.userPreferences || {};
      const sessionInfo = request.context?.sessionInfo || {};
      
      const systemPrompt = SYSTEM_PROMPTS.FIR_CLASSIFICATION
        .replace('{language}', userPrefs.language || 'english')
        .replace('{expertise}', userPrefs.expertise || 'beginner')
        .replace('{role}', userPrefs.role || 'officer')
        .replace('{topics}', sessionInfo.topics?.join(', ') || 'none');

      const messages = [
        { role: 'system', content: systemPrompt },
        ...(request.context?.previousMessages?.map((msg: any) => ({
          role: msg.type === 'user' ? 'user' : 'assistant',
          content: msg.text
        })) || []),
        { role: 'user', content: request.message }
      ];

      const response = await fetch(AI_CONFIG.OPENAI.ENDPOINT, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
          'Authorization': `Bearer ${AI_CONFIG.OPENAI.API_KEY}`,
        },
        body: JSON.stringify({
          model: AI_CONFIG.OPENAI.MODEL,
          messages,
          max_tokens: AI_CONFIG.OPENAI.MAX_TOKENS,
          temperature: AI_CONFIG.OPENAI.TEMPERATURE,
          stream: false,
        }),
      });

      if (!response.ok) {
        const errorData = await response.json().catch(() => ({}));
        throw new Error(`OpenAI API error: ${response.status} ${response.statusText} - ${errorData.error?.message || ''}`);
      }

      const data = await response.json();
      const aiResponse = data.choices[0]?.message?.content || 'I apologize, but I encountered an error processing your request.';

      // Generate contextual suggestions
      const suggestions = getSuggestions(request.message, request.context);

      return {
        text: aiResponse,
        sessionId: request.sessionId || `session_${Date.now()}`,
        suggestions,
        actions: [
          { label: "Classify FIR" },
          { label: "Show Analytics" }
        ]
      };

    } catch (error: any) {
      console.error('OpenAI API error:', error);
      throw new Error(`Failed to get AI response: ${error.message || 'Unknown error'}`);
    }
  },

  // Claude integration (placeholder)
  async sendToClaude(request: ChatRequest): Promise<ChatResponse> {
    // TODO: Implement Claude API call
    throw new Error('Claude integration not implemented yet');
  },

  // Custom AI backend integration (placeholder)
  async sendToCustomAI(request: ChatRequest): Promise<ChatResponse> {
    // TODO: Implement custom AI backend call
    throw new Error('Custom AI integration not implemented yet');
  },

  // Get chat context/history
  async getContext(sessionId: string): Promise<any> {
    // TODO: Implement context retrieval
    return {
      sessionId,
      messages: [],
      userPreferences: {}
    };
  },

  // Update user preferences
  async updatePreferences(preferences: any): Promise<void> {
    // TODO: Implement preferences update
    console.log('Updating preferences:', preferences);
  }
}; 