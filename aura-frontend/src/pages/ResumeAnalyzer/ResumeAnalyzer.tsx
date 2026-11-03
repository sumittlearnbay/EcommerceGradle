import { Box, Button, Paper, Typography } from '@mui/material';

const ResumeAnalyzerPage = () => {
  return (
    <Box sx={{ p: 3 }}>
      <Typography variant="h4">Resume Analyzer</Typography>
      <Paper sx={{ p: 2, mt: 2 }}>
        <Button variant="contained" component="label">
          Upload Resume
          <input type="file" hidden />
        </Button>
      </Paper>
    </Box>
  );
};

export default ResumeAnalyzerPage;
