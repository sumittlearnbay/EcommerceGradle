import { Box, Typography } from '@mui/material';
import { Mic, MicOff } from '@mui/icons-material';

interface MicrophoneStatusProps {
  isListening: boolean;
}

const MicrophoneStatus = ({ isListening }: MicrophoneStatusProps) => {
  return (
    <Box sx={{ display: 'flex', alignItems: 'center', p: 2 }}>
      {isListening ? <Mic color="success" /> : <MicOff color="error" />}
      <Typography variant="body2" sx={{ ml: 1 }}>
        {isListening ? 'Microphone is ON' : 'Microphone is OFF'}
      </Typography>
    </Box>
  );
};

export default MicrophoneStatus;
