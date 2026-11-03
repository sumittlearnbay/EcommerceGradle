import { Router } from 'express';
import prisma from '../db';

const router = Router();

// A placeholder for extracting user ID from a JWT
const getUserIdFromRequest = (req: any): string => {
  // In a real app, you would get this from a decoded JWT token
  // For now, we'll use a hardcoded ID for a test user
  return 'a1b2c3d4-e5f6-7890-1234-567890abcdef';
};

// GET /api/credits - Fetch credit balance and transactions
router.get('/', async (req, res) => {
  try {
    const userId = getUserIdFromRequest(req);

    // Create a user and credit account if they don't exist for testing
    let creditAccount = await prisma.creditAccount.findUnique({
      where: { userId },
    });

    if (!creditAccount) {
      await prisma.user.upsert({
        where: { id: userId },
        update: {},
        create: { id: userId, email: 'test@example.com', name: 'Test User' },
      });
      creditAccount = await prisma.creditAccount.create({
        data: { userId, balance: 100 }, // Start with 100 credits for demo
      });
    }

    const transactions = await prisma.creditTransaction.findMany({
      where: { accountId: creditAccount.id },
      orderBy: { createdAt: 'desc' },
      take: 50, // Limit to the last 50 transactions
    });

    res.json({
      balance: creditAccount.balance,
      transactions,
    });
  } catch (error) {
    console.error('Failed to fetch credit details:', error);
    res.status(500).json({ error: 'Internal server error' });
  }
});

// POST /api/credits/deduct - Deduct credits for a specific action
router.post('/deduct', async (req, res) => {
    const { amount, description } = req.body;
    if (!amount || typeof amount !== 'number' || amount <= 0) {
        return res.status(400).json({ error: 'Invalid deduction amount.' });
    }

    try {
        const userId = getUserIdFromRequest(req);
        const creditAccount = await prisma.creditAccount.findUnique({
            where: { userId },
        });

        if (!creditAccount || creditAccount.balance < amount) {
            return res.status(402).json({ error: 'Insufficient credits.' });
        }

        // Perform the deduction and log the transaction in one go
        const [, transaction] = await prisma.$transaction([
            prisma.creditAccount.update({
                where: { userId },
                data: { balance: { decrement: amount } },
            }),
            prisma.creditTransaction.create({
                data: {
                    accountId: creditAccount.id,
                    type: 'usage',
                    amount: -amount,
                    description: description || 'AI service usage',
                },
            }),
        ]);

        res.status(200).json(transaction);
    } catch (error) {
        console.error('Failed to deduct credits:', error);
        res.status(500).json({ error: 'Internal server error' });
    }
});

export default router;
