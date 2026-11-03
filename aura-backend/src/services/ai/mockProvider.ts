import { AIProvider, AIResponse } from './provider';

export class MockAIProvider implements AIProvider {
  async generateAnswer(question: string, mode: 'short' | 'detailed' | 'star'): Promise<AIResponse> {
    console.log(`[MockAIProvider] Generating a ${mode} answer for: "${question}"`);
    
    // Simulate network delay
    await new Promise(resolve => setTimeout(resolve, 500));

    return {
      answer: `This is a high-quality, mock ${mode} answer for the question: "${question}". It demonstrates the expected structure of a real AI response.`,
      confidence: 88,
      keywords: ['mock', 'test-data', mode],
    };
  }
}
