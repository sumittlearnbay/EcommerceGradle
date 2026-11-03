import { Router } from 'express';
import prisma from '../db';
import { AuthRequest } from '../middleware/authMiddleware';
import { encrypt } from '../services/security/crypto';
import { AIProviderFactory } from '../services/ai/AIProviderFactory';

const router = Router();

router.get('/', async (req: AuthRequest, res) => {
  const userId = req.user?.id;
  if (!userId) return res.status(401).json({ error: 'Authentication error.' });

  try {
    const configs = await prisma.aIProviderConfig.findMany({
      where: { userId },
      select: { id: true, provider: true, baseUrl: true, model: true, isActive: true, createdAt: true },
    });
    res.status(200).json(configs);
  } catch (error) {
    res.status(500).json({ error: 'Server error fetching providers.' });
  }
});

router.post('/', async (req: AuthRequest, res) => {
  const userId = req.user?.id;
  if (!userId) return res.status(401).json({ error: 'Authentication error.' });

  const { provider, apiKey, baseUrl, model } = req.body;
  if (!provider) return res.status(400).json({ error: 'Provider name is required.' });

  try {
    const encryptedApiKey = apiKey ? encrypt(apiKey) : null;

    const newConfig = await prisma.aIProviderConfig.create({
      data: {
        userId,
        provider,
        apiKey: encryptedApiKey,
        baseUrl,
        model,
      },
    });
    res.status(201).json(newConfig);
  } catch (error) {
    res.status(500).json({ error: 'Server error creating provider configuration.' });
  }
});

router.put('/:id', async (req: AuthRequest, res) => {
    const userId = req.user?.id;
    const { id } = req.params;
    const { apiKey, baseUrl, model } = req.body;

    try {
        const existingConfig = await prisma.aIProviderConfig.findFirst({ where: { id, userId } });
        if (!existingConfig) return res.status(404).json({ error: 'Configuration not found.' });

        const dataToUpdate: any = { baseUrl, model };
        if (apiKey) {
            dataToUpdate.apiKey = encrypt(apiKey);
        }

        const updatedConfig = await prisma.aIProviderConfig.update({
            where: { id },
            data: dataToUpdate,
        });
        res.status(200).json(updatedConfig);
    } catch (error) {
        res.status(500).json({ error: 'Server error updating provider configuration.' });
    }
});

router.delete('/:id', async (req: AuthRequest, res) => {
    const userId = req.user?.id;
    const { id } = req.params;

    try {
        const config = await prisma.aIProviderConfig.findFirst({ where: { id, userId } });
        if (!config) return res.status(404).json({ error: 'Configuration not found.' });

        await prisma.aIProviderConfig.delete({ where: { id } });
        res.status(204).send();
    } catch (error) {
        res.status(500).json({ error: 'Server error deleting provider configuration.' });
    }
});

router.post('/:id/activate', async (req: AuthRequest, res) => {
    const userId = req.user?.id;
    const { id } = req.params;

    try {
        const configToActivate = await prisma.aIProviderConfig.findFirst({ where: { id, userId } });
        if (!configToActivate) return res.status(404).json({ error: 'Configuration not found.' });

        await prisma.$transaction([
            prisma.aIProviderConfig.updateMany({
                where: { userId, NOT: { id } },
                data: { isActive: false },
            }),
            prisma.aIProviderConfig.update({
                where: { id },
                data: { isActive: true },
            }),
        ]);
        res.status(200).json({ message: `${configToActivate.provider} is now the active provider.` });
    } catch (error) {
        res.status(500).json({ error: 'Server error activating provider.' });
    }
});

router.post('/test', async (req: AuthRequest, res) => {
    const userId = req.user?.id;
    if (!userId) return res.status(401).json({ error: 'Authentication error.' });

    try {
        const provider = await AIProviderFactory.getProvider(userId);
        if (!provider) {
            return res.status(404).json({ success: false, error: 'No active provider found to test.' });
        }
        
        const startTime = Date.now();
        await provider.generateAnswer("Test prompt", "gpt-3.5-turbo");
        const latency = Date.now() - startTime;

        res.status(200).json({ success: true, latency });
    } catch (error: any) {
        res.status(500).json({ success: false, error: error.message });
    }
});

export default router;
