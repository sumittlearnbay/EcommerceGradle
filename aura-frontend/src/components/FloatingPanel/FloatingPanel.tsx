import { Paper, IconButton } from '@mui/material';
import { useState } from 'react';
import MinimizeIcon from '@mui/icons-material/Minimize';
import RestoreIcon from '@mui/icons-material/Restore';

const FloatingPanel = ({ children }: { children: React.ReactNode }) => {
  const [isMinimized, setIsMinimized] = useState(false);

  return (
    <Paper
      sx={{
        position: 'fixed',
        bottom: 20,
        right: 20,
        width: isMinimized ? 50 : 300,
        height: isMinimized ? 50 : 400,
        transition: 'all 0.3s',
      }}
    >
      <IconButton onClick={() => setIsMinimized(!isMinimized)}>
        {isMinimized ? <RestoreIcon /> : <MinimizeIcon />}
      </IconButton>
      {!isMinimized && children}
    </Paper>
  );
};

export default FloatingPanel;
