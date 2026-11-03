import { Router } from 'express';
import prisma from '../db';
import { AuthRequest } from '../middleware/authMiddleware';

const router = Router();

const AI_ANSWER_COST = 10; // Cost per answer generation

// POST /api/ai/generate
router.post('/generate', async (req: AuthRequest, res) => {
  const userId = req.user?.id;
  if (!userId) return res.status(401).json({ error: 'Authentication error.' });

  const { question, mode = 'detailed' } = req.body;
  if (!question) {
    return res.status(400).json({ error: 'A question is required.' });
  }

  try {
    // 1. Verify user has enough credits
    const creditAccount = await prisma.creditAccount.findUnique({ where: { userId } });
    if (!creditAccount || creditAccount.balance < AI_ANSWER_COST) {
      return res.status(402).json({ error: 'Insufficient credits to generate answer.' });
    }

    // 2. Simulate AI response
    const simulatedResponse = {
      answer: `This is a simulated ${mode} answer for the question: "${question}"`,
      confidence: 95,
      keywords: ['simulated', 'response', mode],
    };

    // 3. Use a transaction to deduct credits and store the interaction
    const [, session] = await prisma.$transaction([
      // Deduct credits
      prisma.creditAccount.update({
        where: { userId },
        data: {
          balance: { decrement: AI_ANSWER_COST },
          transactions: {
            create: {
              type: 'usage',
              amount: -AI_ANSWER_COST,
              description: `AI Answer: ${question.substring(0, 30)}...`,
            },
          },
        },
      }),
      // Create a new session and messages
      prisma.interviewSession.create({
        data: {
          userId,
          messages: {
            create: [
              { role: 'user', content: question },
              {
                role: 'ai',
                content: simulatedResponse.answer,
                metadata: JSON.stringify({
                  confidence: simulatedResponse.confidence,
                  keywords: simulatedResponse.keywords,
                }),
              },
            ],
          },
        },
        include: { messages: true },
      }),
    ]);

    // 4. Return the AI response and the session details
    res.status(201).json({
      ...simulatedResponse,
      sessionId: session.id,
      messages: session.messages,
    });

  } catch (error) {
    console.error('AI generation error:', error);
    res.status(500).json({ error: 'Server error during AI generation.' });
  }
});

export default router;
