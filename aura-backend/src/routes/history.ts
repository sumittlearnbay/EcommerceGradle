import { Router } from 'express';
import prisma from '../db';
import { AuthRequest } from '../middleware/authMiddleware';

const router = Router();

// GET /api/history - Get a list of all interview sessions for the user
router.get('/', async (req: AuthRequest, res) => {
  const userId = req.user?.id;
  if (!userId) return res.status(401).json({ error: 'Authentication error.' });

  try {
    const sessions = await prisma.interviewSession.findMany({
      where: { userId },
      orderBy: { createdAt: 'desc' },
      // Optionally, include the first message to show a preview
      include: {
        messages: {
          orderBy: { createdAt: 'asc' },
          take: 1,
        },
      },
    });
    res.status(200).json(sessions);
  } catch (error) {
    res.status(500).json({ error: 'Server error fetching session history.' });
  }
});

// GET /api/history/:id - Get a single session with all its messages
router.get('/:id', async (req: AuthRequest, res) => {
  const userId = req.user?.id;
  const { id } = req.params;

  try {
    const session = await prisma.interviewSession.findFirst({
      where: { id, userId }, // Ensure user can only access their own sessions
      include: {
        messages: {
          orderBy: { createdAt: 'asc' },
        },
      },
    });

    if (!session) {
      return res.status(404).json({ error: 'Session not found.' });
    }

    res.status(200).json(session);
  } catch (error) {
    res.status(500).json({ error: 'Server error fetching session details.' });
  }
});

// DELETE /api/history/:id - Delete a session and its messages
router.delete('/:id', async (req: AuthRequest, res) => {
  const userId = req.user?.id;
  const { id } = req.params;

  try {
    // First, verify the session belongs to the user to prevent unauthorized deletion
    const session = await prisma.interviewSession.findFirst({
      where: { id, userId },
    });

    if (!session) {
      return res.status(404).json({ error: 'Session not found or you do not have permission to delete it.' });
    }

    // Prisma's cascading delete will handle the related messages
    await prisma.interviewSession.delete({
      where: { id },
    });

    res.status(204).send(); // 204 No Content is standard for a successful deletion
  } catch (error) {
    res.status(500).json({ error: 'Server error deleting session.' });
  }
});

export default router;
