import { Box, Typography } from '@mui/material';

const AppLogo = () => {
  return (
    <Box sx={{ display: 'flex', alignItems: 'center' }}>
      <img src="/vite.svg" alt="Aura Logo" style={{ height: 40, marginRight: 10 }} />
      <Typography variant="h6" noWrap component="div">
        Aura
      </Typography>
    </Box>
  );
};

export default AppLogo;
