import { AIProvider } from './provider';
import { MockAIProvider } from './mockProvider';
import { OpenAIAIProvider } from './openaiProvider';

const getAIProvider = (): AIProvider => {
  const providerType = process.env.AI_PROVIDER || 'mock';

  console.log(`[AIService] Using AI provider: ${providerType}`);

  switch (providerType) {
    case 'openai':
      try {
        return new OpenAIAIProvider();
      } catch (error) {
        console.error("Failed to initialize OpenAI provider, falling back to mock.", error);
        return new MockAIProvider();
      }
    // case 'gemini':
    //   return new GeminiAIProvider();
    default:
      return new MockAIProvider();
  }
};

export const aiProvider = getAIProvider();
