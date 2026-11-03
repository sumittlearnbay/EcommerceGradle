import { useState, useRef } from 'react';
import { Paper, Box, IconButton, Typography } from '@mui/material';
import { DragIndicator, Close, OpenInFull, Minimize } from '@mui/icons-material';
import { useFloatingAssistant } from '@/context/FloatingAssistantContext';
import LiveTranscriptPanel from '@/features/interview/components/LiveTranscriptPanel';
import AiSuggestionsPanel from '@/features/interview/components/AiSuggestionsPanel';
import MicrophoneStatus from '@/features/interview/components/MicrophoneStatus';

const FloatingAssistant = () => {
  const { mode, position, setPosition, size, setSize, setMode } = useFloatingAssistant();
  const [isDragging, setIsDragging] = useState(false);
  const dragStartPos = useRef({ x: 0, y: 0 });
  const elementStartPos = useRef({ x: 0, y: 0 });

  const handleMouseDown = (e: React.MouseEvent<HTMLDivElement>) => {
    setIsDragging(true);
    dragStartPos.current = { x: e.clientX, y: e.clientY };
    elementStartPos.current = position;
    document.body.style.userSelect = 'none';
  };

  const handleMouseMove = (e: MouseEvent) => {
    if (!isDragging) return;
    const dx = e.clientX - dragStartPos.current.x;
    const dy = e.clientY - dragStartPos.current.y;
    setPosition({
      x: elementStartPos.current.x + dx,
      y: elementStartPos.current.y + dy,
    });
  };

  const handleMouseUp = () => {
    setIsDragging(false);
    document.body.style.userSelect = 'auto';
  };

  useEffect(() => {
    if (isDragging) {
      document.addEventListener('mousemove', handleMouseMove);
      document.addEventListener('mouseup', handleMouseUp);
    }
    return () => {
      document.removeEventListener('mousemove', handleMouseMove);
      document.removeEventListener('mouseup', handleMouseUp);
    };
  }, [isDragging]);

  if (mode === 'full') {
    return null; // In full mode, the component is not rendered as a float
  }

  if (mode === 'compact') {
    return (
      <Paper
        elevation={10}
        sx={{
          position: 'fixed',
          left: position.x,
          top: position.y,
          width: 60,
          height: 60,
          borderRadius: '50%',
          cursor: 'pointer',
          display: 'flex',
          alignItems: 'center',
          justifyContent: 'center',
          zIndex: 1300,
        }}
        onMouseDown={handleMouseDown}
        onClick={() => !isDragging && setMode('assistant')}
      >
        <Mic />
      </Paper>
    );
  }

  return (
    <Paper
      elevation={10}
      sx={{
        position: 'fixed',
        left: position.x,
        top: position.y,
        width: size.width,
        height: size.height,
        zIndex: 1300,
        display: 'flex',
        flexDirection: 'column',
        resize: 'both',
        overflow: 'hidden',
      }}
      onMouseUp={(e) => setSize({ width: e.currentTarget.offsetWidth, height: e.currentTarget.offsetHeight })}
    >
      <Box
        onMouseDown={handleMouseDown}
        sx={{
          cursor: 'move',
          display: 'flex',
          alignItems: 'center',
          p: 1,
          backgroundColor: 'primary.main',
          color: 'primary.contrastText',
        }}
      >
        <DragIndicator />
        <Typography sx={{ flexGrow: 1, ml: 1 }}>AI Assistant</Typography>
        <IconButton color="inherit" size="small" onClick={() => setMode('full')}>
          <OpenInFull />
        </IconButton>
        <IconButton color="inherit" size="small" onClick={() => setMode('compact')}>
          <Minimize />
        </IconButton>
      </Box>
      <Box sx={{ p: 1, flexGrow: 1, display: 'flex', flexDirection: 'column', gap: 1 }}>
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

export default FloatingAssistant;
