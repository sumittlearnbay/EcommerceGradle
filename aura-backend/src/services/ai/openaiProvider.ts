import OpenAI from 'openai';
import { AIProvider, AIResponse } from './provider';

export class OpenAIAIProvider implements AIProvider {
  private openai: OpenAI;

  constructor() {
    if (!process.env.OPENAI_API_KEY) {
      throw new Error('OpenAI API key is not configured.');
    }
    this.openai = new OpenAI({
      apiKey: process.env.OPENAI_API_KEY,
    });
  }

  async generateAnswer(question: string, mode: 'short' | 'detailed' | 'star'): Promise<AIResponse> {
    const systemPrompt = `You are an expert interview assistant. Generate an answer for the following question.
    Mode: ${mode}.
    Format your response as a JSON object with three keys: "answer" (string), "confidence" (number 0-100), and "keywords" (string array).`;

    const completion = await this.openai.chat.completions.create({
      model: 'gpt-3.5-turbo',
      messages: [
        { role: 'system', content: systemPrompt },
        { role: 'user', content: question },
      ],
      response_format: { type: 'json_object' },
    });

    const content = completion.choices[0].message.content;
    if (!content) {
      throw new Error('Received an empty response from OpenAI.');
    }

    // Basic validation of the parsed object
    const parsed = JSON.parse(content) as AIResponse;
    if (!parsed.answer || !parsed.confidence || !parsed.keywords) {
        throw new Error('OpenAI response did not match the expected format.');
    }

    return parsed;
  }
}
