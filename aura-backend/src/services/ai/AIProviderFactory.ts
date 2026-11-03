import prisma from '../../db';
import { decrypt } from '../security/crypto';
import { AIProvider } from './providers/provider';
import { OpenAICompatibleProvider } from './providers/OpenAICompatibleProvider';
import { OllamaProvider } from './providers/OllamaProvider';

// A simple in-memory cache to avoid fetching the config on every request
const providerCache = new Map<string, AIProvider>();

export const AIProviderFactory = {
  getProvider: async (userId: string): Promise<AIProvider | null> => {
    providerCache.clear(); // Invalidate cache for development simplicity

    if (providerCache.has(userId)) {
      return providerCache.get(userId)!;
    }

    const config = await prisma.aIProviderConfig.findFirst({
      where: { userId, isActive: true },
    });

    if (!config) {
      console.warn(`[AIProviderFactory] No active AI provider found for user ${userId}.`);
      return null;
    }

    let provider: AIProvider;

    try {
      switch (config.provider.toLowerCase()) {
        case 'openai':
        case 'groq':
        case 'openrouter':
        case 'mistral':
        case 'together':
        case 'perplexity':
        case 'deepseek':
        case 'cohere':
        case 'lm studio':
        case 'azure openai':
          if (!config.apiKey) throw new Error('API key is missing for this provider.');
          const decryptedApiKey = decrypt(config.apiKey);
          provider = new OpenAICompatibleProvider(decryptedApiKey, config.baseUrl);
          break;
        
        case 'ollama':
          if (!config.baseUrl) throw new Error('Base URL is missing for Ollama provider.');
          provider = new OllamaProvider(config.baseUrl);
          break;

        default:
          throw new Error(`Unsupported AI provider: ${config.provider}`);
      }

      providerCache.set(userId, provider);
      return provider;

    } catch (error: any) {
      console.error(`[AIProviderFactory] Failed to create provider for user ${userId}:`, error.message);
      return null;
    }
  },
};
