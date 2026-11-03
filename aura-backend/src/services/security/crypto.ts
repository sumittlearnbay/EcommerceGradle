import { createCipheriv, createDecipheriv, scryptSync } from 'crypto';

const algorithm = 'aes-256-cbc';
const secret = process.env.ENCRYPTION_KEY;

if (!secret || secret.length !== 32) {
  throw new Error('ENCRYPTION_KEY must be a 32-character string in your .env file.');
}

const key = scryptSync(secret, 'salt', 32);

export const encrypt = (text: string): string => {
  const iv = Buffer.alloc(16, 0);
  const cipher = createCipheriv(algorithm, key, iv);
  let encrypted = cipher.update(text, 'utf8', 'hex');
  encrypted += cipher.final('hex');
  return encrypted;
};

export const decrypt = (encryptedText: string): string => {
  const iv = Buffer.alloc(16, 0);
  const decipher = createDecipheriv(algorithm, key, iv);
  let decrypted = decipher.update(encryptedText, 'hex', 'utf8');
  decrypted += decipher.final('utf8');
  return decrypted;
};
