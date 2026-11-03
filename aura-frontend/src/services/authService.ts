import api from './api';
import { User } from '@/types';

interface LoginResponse {
  token: string;
  user: User;
}

const login = async (email: string, password: string): Promise<LoginResponse> => {
  const response = await api.post<LoginResponse>('/auth/login', {
    email,
    password,
  });
  return response.data;
};

const authService = {
  login,
};

export default authService;
