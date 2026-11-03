import { createBrowserRouter, RouterProvider, Navigate } from 'react-router-dom';
import LoginPage from '@/features/auth/LoginPage';
import DashboardPage from '@/features/dashboard/DashboardPage';
import ProtectedRoute from './ProtectedRoute';
import MainLayout from '@/components/layout/MainLayout';
import InterviewAssistantPage from '@/features/interview/InterviewAssistantPage';
import ResumeAnalyzerPage from '@/features/resume/ResumeAnalyzerPage';
import HistoryPage from '@/features/history/HistoryPage';
import QuestionBankPage from '@/features/question-bank/QuestionBankPage';
import SettingsPage from '@/features/settings/SettingsPage';

const AppRouter = () => {
  const router = createBrowserRouter([
    {
      path: '/login',
      element: <LoginPage />,
    },
    {
      path: '/',
      element: <ProtectedRoute />,
      children: [
        {
          element: <MainLayout />,
          children: [
            {
              index: true,
              element: <Navigate to="/dashboard" replace />,
            },
            {
              path: 'dashboard',
              element: <DashboardPage />,
            },
            {
              path: 'interview',
              element: <InterviewAssistantPage />,
            },
            {
              path: 'resume-analyzer',
              element: <ResumeAnalyzerPage />,
            },
            {
              path: 'history',
              element: <HistoryPage />,
            },
            {
              path: 'question-bank',
              element: <QuestionBankPage />,
            },
            {
              path: 'settings',
              element: <SettingsPage />,
            },
          ],
        },
      ],
    },
  ]);

  return <RouterProvider router={router} />;
};

export default AppRouter;
