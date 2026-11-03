import { Paper, Typography } from '@mui/material';

interface QuestionDetectionProps {
  currentQuestion: string | null;
}

const QuestionDetection = ({ currentQuestion }: QuestionDetectionProps) => {
  return (
    <Paper elevation={3} sx={{ p: 2, mt: 2 }}>
      <Typography variant="h6" gutterBottom>
        Detected Question
      </Typography>
      <Typography variant="body1">
        {currentQuestion || 'No question detected yet...'}
      </Typography>
    </Paper>
  );
};

export default QuestionDetection;
