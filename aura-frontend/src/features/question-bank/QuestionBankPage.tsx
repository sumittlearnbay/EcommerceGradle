import { Box, Typography, Paper } from '@mui/material';

const QuestionBankPage = () => {
  return (
    <Box>
      <Typography variant="h4" gutterBottom>
        Question Bank
      </Typography>
      <Paper sx={{ p: 2 }}>
        <Typography>
          This feature is under development. Here you will be able to manage and
          browse a bank of interview questions.
        </Typography>
      </Paper>
    </Box>
  );
};

export default QuestionBankPage;
