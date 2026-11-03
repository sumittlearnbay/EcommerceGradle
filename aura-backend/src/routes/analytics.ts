import { Router } from 'express';
import prisma from '../db';
import { AuthRequest } from '../middleware/authMiddleware';

const router = Router();

// GET /api/analytics/summary
router.get('/summary', async (req: AuthRequest, res) => {
  const userId = req.user?.id;
  if (!userId) return res.status(401).json({ error: 'Authentication error.' });

  try {
    // Use Prisma's aggregation capabilities to perform calculations in the database
    const sessionCount = await prisma.interviewSession.count({
      where: { userId },
    });

    const resumeAnalysesCount = await prisma.resumeAnalysis.count({
      where: { userId },
    });

    const creditAccount = await prisma.creditAccount.findUnique({
      where: { userId },
    });

    if (!creditAccount) {
      return res.status(404).json({ error: 'Credit account not found.' });
    }

    const creditsConsumed = await prisma.creditTransaction.aggregate({
      _sum: {
        amount: true,
      },
      where: {
        accountId: creditAccount.id,
        type: 'usage', // Only sum up usage transactions
      },
    });
    
    // Since the amounts are negative, we need to negate the sum
    const totalCreditsConsumed = creditsConsumed._sum.amount ? -creditsConsumed._sum.amount : 0;

    // This is a simplified metric. A real implementation might involve more complex logic.
    const questionsAnswered = await prisma.interviewMessage.count({
        where: {
            session: {
                userId: userId,
            },
            role: 'ai',
        }
    });

    // Note: Average confidence is not implemented as it requires parsing JSON strings
    // from the 'metadata' field, which is inefficient to do in the database with SQLite.
    // This would be calculated on the client-side or in a separate, dedicated analytics process.

    res.status(200).json({
      sessionsCompleted: sessionCount,
      creditsConsumed: totalCreditsConsumed,
      resumeAnalysesCompleted: resumeAnalysesCount,
      questionsAnswered: questionsAnswered,
      averageConfidence: 0, // Placeholder as per note above
    });

  } catch (error) {
    console.error('Analytics summary error:', error);
    res.status(500).json({ error: 'Server error fetching analytics summary.' });
  }
});

export default router;
