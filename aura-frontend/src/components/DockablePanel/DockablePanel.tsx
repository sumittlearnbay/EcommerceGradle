import { Paper, IconButton } from '@mui/material';
import { useState } from 'react';
import DockIcon from '@mui/icons-material/Dock';

const DockablePanel = ({ children }: { children: React.ReactNode }) => {
  const [isDocked, setIsDocked] = useState(false);

  return (
    <Paper
      sx={{
        position: isDocked ? 'static' : 'fixed',
        bottom: 20,
        right: 20,
        width: 300,
        height: 400,
      }}
    >
      <IconButton onClick={() => setIsDocked(!isDocked)}>
        <DockIcon />
      </IconButton>
      {children}
    </Paper>
  );
};

export default DockablePanel;
