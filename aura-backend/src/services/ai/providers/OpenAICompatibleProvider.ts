import OpenAI from 'openai';
import { AIProvider, AIResponse } from './provider';

export class OpenAICompatibleProvider implements AIProvider {
  private openai: OpenAI;

  constructor(apiKey: string, baseUrl?: string | null) {
    this.openai = new OpenAI({
      apiKey: apiKey,
      baseURL: baseUrl || undefined,
      timeout: 30 * 1000,
      maxRetries: 2,
    });
  }

  async generateAnswer(question: string, model: string): Promise<AIResponse> {
    const systemPrompt = `You are an expert interview assistant. Generate an answer for the following question. Format your response as a valid JSON object with three keys: "answer" (string), "confidence" (a number between 0 and 100), and "keywords" (an array of strings).`;

    try {
      const completion = await this.openai.chat.completions.create({
        model: model,
        messages: [
          { role: 'system', content: systemPrompt },
          { role: 'user', content: question },
        ],
        response_format: { type: 'json_object' },
      });

      const content = completion.choices[0].message.content;
      if (!content) {
        throw new Error('Received an empty response from the AI provider.');
      }

      const parsed = JSON.parse(content) as AIResponse;
      if (typeof parsed.answer !== 'string' || typeof parsed.confidence !== 'number' || !Array.isArray(parsed.keywords)) {
        throw new Error('AI provider response did not match the expected format.');
      }
      return parsed;
    } catch (error: any) {
      console.error("Error calling OpenAI-compatible API:", error.message);
      throw new Error('Failed to get a valid response from the AI provider.');
    }
  }
}
