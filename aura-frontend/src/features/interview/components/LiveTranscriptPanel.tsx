import { Paper, Typography, Box } from '@mui/material';

interface LiveTranscriptPanelProps {
  transcript: string;
}

const LiveTranscriptPanel = ({ transcript }: LiveTranscriptPanelProps) => {
  return (
    <Paper elevation={3} sx={{ p: 2, height: '100%', overflowY: 'auto' }}>
      <Typography variant="h6" gutterBottom>
        Live Transcript
      </Typography>
      <Box>
        <Typography variant="body1" sx={{ whiteSpace: 'pre-wrap' }}>
          {transcript || 'Transcript will appear here...'}
        </Typography>
      </Box>
    </Paper>
  );
};

export default LiveTranscriptPanel;
