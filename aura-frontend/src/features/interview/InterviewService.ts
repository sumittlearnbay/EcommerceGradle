import api from '@/services/api';

interface StartSessionResponse {
  id: string;
  userId: string;
  createdAt: string;
}

interface AIResponse {
  answer: string;
  confidence: number;
  keywords: string[];
  sessionId: string;
}

const startInterview = async (): Promise<StartSessionResponse> => {
  const response = await api.post('/interview/start');
  return response.data;
};

const sendTranscript = async (sessionId: string, text: string, role: 'user' | 'ai' = 'user'): Promise<void> => {
  await api.post('/interview/transcript', { sessionId, text, role });
};

const stopInterview = async (sessionId: string): Promise<{ message: string }> => {
  const response = await api.post('/interview/stop', { sessionId });
  return response.data;
};

const generateAnswer = async (sessionId: string, question: string, mode: 'short' | 'detailed' | 'star' = 'detailed'): Promise<AIResponse> => {
  const response = await api.post('/ai/generate', { question, mode });
  return response.data;
};

export const InterviewService = {
  startInterview,
  sendTranscript,
  stopInterview,
  generateAnswer,
};
