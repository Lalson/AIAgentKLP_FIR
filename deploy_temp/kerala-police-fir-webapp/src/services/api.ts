import { auth } from './firebase';

const API_BASE_URL = process.env.REACT_APP_API_BASE_URL || 'http://localhost:8000';

// Get auth token for API requests
const getAuthToken = async (): Promise<string | null> => {
  const user = auth.currentUser;
  if (user) {
    return await user.getIdToken();
  }
  return null;
};

// API request helper
const apiRequest = async (
  endpoint: string,
  options: RequestInit = {}
): Promise<any> => {
  // Temporarily disable auth for testing
  // const token = await getAuthToken();
  
  const config: RequestInit = {
    headers: {
      'Content-Type': 'application/json',
      // ...(token && { Authorization: `Bearer ${token}` }),
      ...options.headers,
    },
    ...options,
  };

  console.log('Making request to:', `${API_BASE_URL}${endpoint}`);
  console.log('Request config:', config);

  const response = await fetch(`${API_BASE_URL}${endpoint}`, config);
  
  console.log('Response status:', response.status);
  console.log('Response headers:', response.headers);
  
  if (!response.ok) {
    const errorData = await response.json().catch(() => ({}));
    console.error('API Error:', errorData);
    throw new Error(errorData.detail || `HTTP error! status: ${response.status}`);
  }
  
  const result = await response.json();
  console.log('Response data:', result);
  return result;
};

// FIR Classification API
export const classifyFIR = async (text: string) => {
  console.log('Making API request with text:', text);
  const result = await apiRequest('/classify_fir', {
    method: 'POST',
    body: JSON.stringify({ text }),
  });
  console.log('API response:', result);
  return result;
};

// Search FIRs API
export const searchFIRs = async (params: {
  crime_type?: string;
  start_date?: string;
  end_date?: string;
  location?: string;
  original_language?: string;
  limit?: number;
  offset?: number;
}) => {
  const searchParams = new URLSearchParams();
  Object.entries(params).forEach(([key, value]) => {
    if (value !== undefined && value !== null) {
      searchParams.append(key, value.toString());
    }
  });
  
  return apiRequest(`/search?${searchParams.toString()}`);
};

// Submit Feedback API
export const submitFeedback = async (data: {
  firId: string;
  correctedCrimeType: string;
  correctedEntities?: {
    location?: string;
    date?: string;
    person?: string;
  };
  comment?: string;
}) => {
  return apiRequest('/feedback', {
    method: 'POST',
    body: JSON.stringify(data),
  });
};

// Get Analytics API
export const getAnalytics = async () => {
  return apiRequest('/analytics');
};

// Health Check API
export const healthCheck = async () => {
  return apiRequest('/health');
};

const apiService = {
  classifyFIR,
  searchFIRs,
  submitFeedback,
  getAnalytics,
  healthCheck,
};

export default apiService; 