import { Router } from 'express';
import prisma from '../db';
import { AuthRequest } from '../middleware/authMiddleware';

const router = Router();

// POST /api/interview/start - Creates a new, empty interview session
router.post('/start', async (req: AuthRequest, res) => {
  const userId = req.user?.id;
  if (!userId) return res.status(401).json({ error: 'Authentication error.' });

  try {
    const newSession = await prisma.interviewSession.create({
      data: {
        userId,
      },
    });
    res.status(201).json(newSession);
  } catch (error) {
    res.status(500).json({ error: 'Server error starting interview session.' });
  }
});

// POST /api/interview/transcript - Adds a transcript message to a session
router.post('/transcript', async (req: AuthRequest, res) => {
  const { sessionId, text, role = 'user' } = req.body;
  if (!sessionId || !text) {
    return res.status(400).json({ error: 'Session ID and text are required.' });
  }

  try {
    // TODO: Verify that the session belongs to the authenticated user
    const message = await prisma.interviewMessage.create({
      data: {
        sessionId,
        role,
        content: text,
      },
    });
    res.status(201).json(message);
  } catch (error) {
    res.status(500).json({ error: 'Server error adding transcript.' });
  }
});

// GET /api/interview/:id - Retrieves a full interview session with all messages
router.get('/:id', async (req: AuthRequest, res) => {
    const userId = req.user?.id;
    const { id } = req.params;
  
    try {
      const session = await prisma.interviewSession.findFirst({
        where: { id, userId },
        include: {
          messages: {
            orderBy: { createdAt: 'asc' },
          },
        },
      });
  
      if (!session) {
        return res.status(404).json({ error: 'Interview session not found.' });
      }
  
      res.status(200).json(session);
    } catch (error) {
      res.status(500).json({ error: 'Server error fetching interview session.' });
    }
});


// POST /api/interview/stop - (Placeholder) This endpoint would handle any finalization logic
router.post('/stop', async (req: AuthRequest, res) => {
    const { sessionId } = req.body;
    if (!sessionId) {
        return res.status(400).json({ error: 'Session ID is required.' });
    }
    // In a real app, this might calculate final scores, etc.
    res.status(200).json({ message: 'Session stopped successfully.' });
});


export default router;
