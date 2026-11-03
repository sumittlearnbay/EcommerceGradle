import { AIProvider, AIResponse } from './provider';
import axios from 'axios';

export class OllamaProvider implements AIProvider {
  private baseUrl: string;

  constructor(baseUrl: string) {
    this.baseUrl = baseUrl;
  }

  async generateAnswer(question: string, model: string): Promise<AIResponse> {
    const systemPrompt = `You are an expert interview assistant. Generate an answer for the following question. Format your response as a valid JSON object with three keys: "answer" (string), "confidence" (a number between 0 and 100), and "keywords" (an array of strings).`;

    try {
      const response = await axios.post(`${this.baseUrl}/api/chat`, {
        model: model,
        format: 'json',
        stream: false,
        messages: [
          { role: 'system', content: systemPrompt },
          { role: 'user', content: question },
        ],
      });

      const content = response.data?.message?.content;
      if (!content) {
        throw new Error('Received an empty response from Ollama.');
      }

      const parsed = JSON.parse(content) as AIResponse;
      if (typeof parsed.answer !== 'string' || typeof parsed.confidence !== 'number' || !Array.isArray(parsed.keywords)) {
        throw new Error('Ollama response did not match the expected format.');
      }
      return parsed;
    } catch (error: any) {
      console.error("Error calling Ollama API:", error.message);
      throw new Error('Failed to get a valid response from the Ollama provider.');
    }
  }
}
