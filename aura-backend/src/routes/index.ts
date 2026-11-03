import { Router } from 'express';
import creditsRouter from './credits';

const router = Router();

router.use('/credits', creditsRouter);
// Other routers like /ai, /analytics, etc. will be added here

export default router;
