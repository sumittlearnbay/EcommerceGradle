import { useState, useEffect } from 'react';
import { Box, Typography, Grid, Paper, Alert } from '@mui/material';
import { BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer } from 'recharts';
import api from '@/services/api';
import LoadingSpinner from '@/components/common/LoadingSpinner';

interface AnalyticsData {
  sessions: number;
  questions: number;
  creditsUsed: number;
  resumeAnalyses: number;
}

const AnalyticsDashboardPage = () => {
  const [data, setData] = useState<AnalyticsData | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    const fetchAnalytics = async () => {
      try {
        const response = await api.get('/analytics/summary');
        setData(response.data);
      } catch (err: any) {
        setError(err.response?.data?.error || 'Failed to fetch analytics data.');
      } finally {
        setLoading(false);
      }
    };
    fetchAnalytics();
  }, []);

  if (loading) {
    return <LoadingSpinner />;
  }

  const chartData = [
    { name: 'Interviews', count: data?.sessions || 0 },
    { name: 'Resumes', count: data?.resumeAnalyses || 0 },
    { name: 'Questions', count: data?.questions || 0 },
  ];

  return (
    <Box>
      <Typography variant="h4" gutterBottom>
        Usage Analytics
      </Typography>
      {error && <Alert severity="error" sx={{ mb: 2 }}>{error}</Alert>}
      {data && (
        <Grid container spacing={3}>
          <Grid item xs={12} md={8}>
            <Paper sx={{ p: 2, height: 400 }}>
              <Typography variant="h6">Activity Overview</Typography>
              <ResponsiveContainer width="100%" height="100%">
                <BarChart data={chartData}>
                  <CartesianGrid strokeDasharray="3 3" />
                  <XAxis dataKey="name" />
                  <YAxis />
                  <Tooltip />
                  <Legend />
                  <Bar dataKey="count" fill="#8884d8" />
                </BarChart>
              </ResponsiveContainer>
            </Paper>
          </Grid>
          <Grid item xs={12} md={4}>
            <Paper sx={{ p: 2, height: '100%' }}>
              <Typography variant="h6">Total Credits Consumed</Typography>
              <Typography variant="h2" color="primary" sx={{ mt: 2 }}>
                {data.creditsUsed}
              </Typography>
            </Paper>
          </Grid>
        </Grid>
      )}
    </Box>
  );
};

export default AnalyticsDashboardPage;
