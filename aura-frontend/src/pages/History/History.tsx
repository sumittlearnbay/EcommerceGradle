import { Box, Paper, Typography, TextField } from '@mui/material';

const HistoryPage = () => {
  return (
    <Box sx={{ p: 3 }}>
      <Typography variant="h4">History</Typography>
      <Paper sx={{ p: 2, mt: 2 }}>
        <TextField fullWidth label="Search" />
      </Paper>
    </Box>
  );
};

export default HistoryPage;
