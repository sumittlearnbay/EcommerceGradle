import { useState, useEffect } from 'react';
import { Box, Typography, Grid, Paper, Alert } from '@mui/material';
import axios from 'axios'; // Using a local axios instance for now
import RemainingCreditsCard from './components/RemainingCreditsCard';
import TransactionHistoryTable from './components/TransactionHistoryTable';
import LoadingSpinner from '@/components/common/LoadingSpinner';

interface Transaction {
  id: string;
  type: string;
  amount: number;
  description: string | null;
  createdAt: string;
}

interface CreditsData {
  balance: number;
  transactions: Transaction[];
}

const CreditsDashboardPage = () => {
  const [creditsData, setCreditsData] = useState<CreditsData | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    const fetchCreditsData = async () => {
      try {
        // In a real app, this would use the central api service
        const response = await axios.get('http://localhost:3001/api/credits');
        setCreditsData(response.data);
      } catch (err) {
        setError('Failed to fetch credit information. Please try again later.');
        console.error(err);
      } finally {
        setLoading(false);
      }
    };

    fetchCreditsData();
  }, []);

  if (loading) {
    return <LoadingSpinner />;
  }

  return (
    <Box>
      <Typography variant="h4" gutterBottom>
        Credits & Billing
      </Typography>
      {error && <Alert severity="error" sx={{ mb: 2 }}>{error}</Alert>}
      {creditsData && (
        <Grid container spacing={3}>
          <Grid item xs={12} md={4}>
            <RemainingCreditsCard balance={creditsData.balance} />
          </Grid>
          <Grid item xs={12} md={8}>
            <Paper sx={{ p: 2, height: '100%' }}>
              <Typography variant="h6" gutterBottom>
                Transaction History
              </Typography>
              <TransactionHistoryTable transactions={creditsData.transactions} />
            </Paper>
          </Grid>
        </Grid>
      )}
    </Box>
  );
};

export default CreditsDashboardPage;
