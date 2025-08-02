// FIR Classification Types
export interface FIRClassificationRequest {
  text: string;
}

export interface EntityInfo {
  location: string | null;
  date: string | null;
  person: string | null;
}

export interface FIRClassificationResponse {
  predictedCrimeType: string;
  confidence: number;
  entities: EntityInfo;
  translatedText?: string;
  originalLanguage: string;
  processingTime: number;
  modelInfo: {
    classification_model: string;
    translation_model: string;
    ner_model: string;
  };
  firId?: string;
}

// Search Types
export interface SearchParams {
  crime_type?: string;
  start_date?: string;
  end_date?: string;
  location?: string;
  original_language?: string;
  limit?: number;
  offset?: number;
}

export interface SearchResponse {
  firs: FIRRecord[];
  total: number;
  limit: number;
  offset: number;
  has_more: boolean;
}

export interface FIRRecord {
  id: string;
  firId: string;
  originalText: string;
  translatedText?: string;
  predictedCrimeType: string;
  confidence: number;
  entities: EntityInfo;
  originalLanguage: string;
  processingTime: number;
  modelInfo: {
    classification_model: string;
    translation_model: string;
    ner_model: string;
  };
  userId: string;
  timestamp: string;
}

// Feedback Types
export interface FeedbackRequest {
  firId: string;
  correctedCrimeType: string;
  correctedEntities?: {
    location?: string;
    date?: string;
    person?: string;
  };
  comment?: string;
}

export interface FeedbackResponse {
  feedbackId: string;
  firId: string;
  correctedCrimeType: string;
  correctedEntities?: {
    location?: string;
    date?: string;
    person?: string;
  };
  comment?: string;
  userId: string;
  timestamp: string;
}

// Analytics Types
export interface AnalyticsResponse {
  total_firs: number;
  top_crime_types: Array<{
    crime_type: string;
    count: number;
  }>;
  top_locations: Array<{
    location: string;
    count: number;
  }>;
  language_distribution: {
    [key: string]: number;
  };
  recent_activity: FIRRecord[];
}

// User Types
export interface User {
  uid: string;
  email: string;
  displayName?: string;
  photoURL?: string;
}

// Form Types
export interface LoginFormData {
  email: string;
  password: string;
}

export interface SignupFormData {
  email: string;
  password: string;
  confirmPassword: string;
}

// UI Types
export interface LoadingState {
  isLoading: boolean;
  error?: string;
}

export interface PaginationState {
  page: number;
  limit: number;
  total: number;
  hasMore: boolean;
}

// Chat Types for AI Agent
export type MessageType = 'user' | 'ai' | 'error';

export interface ChatMessage {
  id: string;
  type: MessageType;
  text: string;
  timestamp: string;
  actions?: Array<{ label: string; onClick?: () => void }>;
  suggestions?: string[];
  onSuggestionClick?: (suggestion: string) => void;
}

export interface ChatRequest {
  message: string;
  sessionId?: string;
  context?: any;
}

export interface ChatResponse {
  text: string;
  sessionId: string;
  actions?: Array<{ label: string }>;
  suggestions?: string[];
} 