import { Box, Button, IconButton } from '@mui/material';
import { PlayArrow, Stop, Pause } from '@mui/icons-material';

interface ControlsPanelProps {
  isInterviewing: boolean;
  onStart: () => void;
  onStop: () => void;
  onPause: () => void;
}

const ControlsPanel = ({ isInterviewing, onStart, onStop, onPause }: ControlsPanelProps) => {
  return (
    <Box sx={{ display: 'flex', justifyContent: 'center', alignItems: 'center', p: 2 }}>
      {!isInterviewing ? (
        <Button
          variant="contained"
          color="primary"
          startIcon={<PlayArrow />}
          onClick={onStart}
          sx={{ mr: 1 }}
        >
          Start Interview
        </Button>
      ) : (
        <>
          <IconButton color="primary" onClick={onPause} sx={{ mr: 1 }}>
            <Pause />
          </IconButton>
          <Button
            variant="contained"
            color="error"
            startIcon={<Stop />}
            onClick={onStop}
          >
            Stop Interview
          </Button>
        </>
      )}
    </Box>
  );
};

export default ControlsPanel;
