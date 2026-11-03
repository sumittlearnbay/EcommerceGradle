import { Paper } from '@mui/material';

const PipView = ({ children }: { children: React.ReactNode }) => {
  return (
    <Paper
      sx={{
        position: 'fixed',
        bottom: 20,
        right: 20,
        width: 300,
        height: 200,
        zIndex: 9999,
      }}
    >
      {children}
    </Paper>
  );
};

export default PipView;
