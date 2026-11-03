export interface AIResponse {
  answer: string;
  confidence: number;
  keywords: string[];
}

export interface AIProvider {
  generateAnswer(question: string, model: string): Promise<AIResponse>;
}
