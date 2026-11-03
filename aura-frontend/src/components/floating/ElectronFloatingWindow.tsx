import { Paper, Box, IconButton, Typography } from '@mui/material';
import { DragIndicator, Close } from '@mui/icons-material';
import LiveTranscriptPanel from '@/features/interview/components/LiveTranscriptPanel';
import AiSuggestionsPanel from '@/features/interview/components/AiSuggestionsPanel';
import MicrophoneStatus from '@/features/interview/components/MicrophoneStatus';

// This component assumes it lives in its own window.
const ElectronFloatingWindow = () => {
  const handleMouseDown = (e: React.MouseEvent<HTMLDivElement>) => {
    // This special CSS property tells Electron that this region is draggable.
    (e.target as HTMLElement).style.webkitAppRegion = 'drag';
  };

  const handleMouseUp = (e: React.MouseEvent<HTMLDivElement>) => {
    (e.target as HTMLElement).style.webkitAppRegion = 'no-drag';
  };

  const handleClose = () => {
    // This sends a message back to the main process to close this specific window.
    window.electronAPI.toggleFloatingWindow();
  };

  return (
    <Paper
      elevation={0} // No shadow needed as it's a frameless window
      sx={{
        width: '100vw',
        height: '100vh',
        display: 'flex',
        flexDirection: 'column',
        overflow: 'hidden',
        border: '1px solid',
        borderColor: 'divider',
        borderRadius: '8px',
        backgroundColor: 'background.paper'
      }}
    >
      <Box
        onMouseDown={handleMouseDown}
        onMouseUp={handleMouseUp}
        sx={{
          display: 'flex',
          alignItems: 'center',
          p: 1,
          backgroundColor: 'primary.main',
          color: 'primary.contrastText',
        }}
      >
        <DragIndicator />
        <Typography sx={{ flexGrow: 1, ml: 1 }}>AI Assistant</Typography>
        <IconButton color="inherit" size="small" onClick={handleClose}>
          <Close />
        </IconButton>
      </Box>
      <Box sx={{ p: 1, flexGrow: 1, display: 'flex', flexDirection: 'column', gap: 1, overflowY: 'auto' }}>
        <Box sx={{ flex: 1, minHeight: 0 }}>
          <LiveTranscriptPanel transcript="Interviewer: Tell me about yourself." />
        </Box>
        <Box sx={{ flex: 1, minHeight: 0 }}>
          <AiSuggestionsPanel suggestions={['Keep it concise.', 'Mention your key skills.']} />
        </Box>
      </Box>
      <MicrophoneStatus isListening={true} />
    </Paper>
  );
};

export default ElectronFloatingWindow;
