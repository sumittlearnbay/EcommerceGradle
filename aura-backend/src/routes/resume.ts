import { Router } from 'express';
import multer from 'multer';
import pdf from 'pdf-parse';
import mammoth from 'mammoth';
import prisma from '../db';
import { AuthRequest } from '../middleware/authMiddleware';

const router = Router();
const upload = multer({ storage: multer.memoryStorage() });

const RESUME_ANALYSIS_COST = 50; // Cost per analysis

// Simulated AI analysis function
const analyzeResumeText = (text: string) => {
  const skills = text.match(/Java|Spring Boot|React|Node.js|TypeScript|Prisma/gi) || [];
  const uniqueSkills = [...new Set(skills.map(skill => skill.toLowerCase()))];
  
  return {
    score: 80 + Math.floor(Math.random() * 15), // Score between 80-95
    recommendations: [
      "Highlight key achievements with quantifiable metrics.",
      "Tailor the summary to the specific job description.",
    ],
    skills: uniqueSkills,
  };
};

// POST /api/resume/upload
router.post('/upload', upload.single('resume'), async (req: AuthRequest, res) => {
  const userId = req.user?.id;
  if (!userId) return res.status(401).json({ error: 'Authentication error.' });

  if (!req.file) {
    return res.status(400).json({ error: 'No resume file uploaded.' });
  }

  try {
    // 1. Check for sufficient credits
    const creditAccount = await prisma.creditAccount.findUnique({ where: { userId } });
    if (!creditAccount || creditAccount.balance < RESUME_ANALYSIS_COST) {
      return res.status(402).json({ error: 'Insufficient credits for resume analysis.' });
    }

    // 2. Parse the file buffer
    let text = '';
    if (req.file.mimetype === 'application/pdf') {
      const data = await pdf(req.file.buffer);
      text = data.text;
    } else if (req.file.mimetype === 'application/vnd.openxmlformats-officedocument.wordprocessingml.document') {
      const { value } = await mammoth.extractRawText({ buffer: req.file.buffer });
      text = value;
    } else {
      return res.status(400).json({ error: 'Unsupported file type. Please upload a PDF or DOCX.' });
    }

    // 3. Simulate AI analysis on the extracted text
    const analysis = analyzeResumeText(text);

    // 4. Deduct credits and save the analysis in a single transaction
    const [, savedAnalysis] = await prisma.$transaction([
      prisma.creditAccount.update({
        where: { userId },
        data: {
          balance: { decrement: RESUME_ANALYSIS_COST },
          transactions: {
            create: {
              type: 'usage',
              amount: -RESUME_ANALYSIS_COST,
              description: `Resume Analysis: ${req.file.originalname}`,
            },
          },
        },
      }),
      prisma.resumeAnalysis.create({
        data: {
          userId,
          filename: req.file.originalname,
          score: analysis.score,
          recommendations: JSON.stringify(analysis.recommendations),
          skills: JSON.stringify(analysis.skills),
        },
      }),
    ]);

    res.status(201).json(savedAnalysis);
  } catch (error) {
    console.error('Resume analysis error:', error);
    res.status(500).json({ error: 'Server error during resume analysis.' });
  }
});

// GET /api/resume/history
router.get('/history', async (req: AuthRequest, res) => {
  const userId = req.user?.id;
  if (!userId) return res.status(401).json({ error: 'Authentication error.' });

  try {
    const analyses = await prisma.resumeAnalysis.findMany({
      where: { userId },
      orderBy: { createdAt: 'desc' },
    });
    res.status(200).json(analyses);
  } catch (error) {
    res.status(500).json({ error: 'Server error fetching resume analysis history.' });
  }
});

// GET /api/resume/:id
router.get('/:id', async (req: AuthRequest, res) => {
    const userId = req.user?.id;
    const { id } = req.params;
  
    try {
      const analysis = await prisma.resumeAnalysis.findFirst({
        where: { id, userId }, // Ensure user can only access their own analysis
      });
  
      if (!analysis) {
        return res.status(404).json({ error: 'Analysis not found.' });
      }
  
      res.status(200).json(analysis);
    } catch (error) {
      res.status(500).json({ error: 'Server error fetching resume analysis.' });
    }
});

export default router;
