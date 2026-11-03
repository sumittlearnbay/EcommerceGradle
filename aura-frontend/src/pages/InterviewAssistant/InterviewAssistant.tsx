import { Box, Button, Paper, Typography } from '@mui/material';

const InterviewAssistantPage = () => {
  return (
    <Box sx={{ display: 'flex', height: '100vh' }}>
      <Box sx={{ flex: 1, p: 2 }}>
        <Paper sx={{ height: '100%', p: 2 }}>
          <Typography variant="h6">Live Transcript</Typography>
        </Paper>
      </Box>
      <Box sx={{ flex: 1, p: 2 }}>
        <Paper sx={{ height: '100%', p: 2 }}>
          <Typography variant="h6">AI Suggestions</Typography>
        </Paper>
      </Box>
      <Box sx={{ width: 300, p: 2 }}>
        <Paper sx={{ height: '100%', p: 2 }}>
          <Typography variant="h6">Controls</Typography>
          <Button variant="contained" color="primary">Start Interview</Button>
          <Button variant="contained" color="secondary">Stop Interview</Button>
        </Paper>
      </Box>
    </Box>
  );
};

export default InterviewAssistantPage;
