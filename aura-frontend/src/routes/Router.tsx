import { createBrowserRouter, RouterProvider } from 'react-router-dom';
import LoginPage from '../pages/Login/Login';

const router = createBrowserRouter([
  {
    path: '/login',
    element: <LoginPage />,
  },
]);

const AppRouter = () => <RouterProvider router={router} />;

export default AppRouter;
