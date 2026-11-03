import { Box, Typography, TextField, Switch, FormControlLabel } from '@mui/material';

const SettingsPage = () => {
  return (
    <Box sx={{ p: 3 }}>
      <Typography variant="h4">Settings</Typography>
      <Box sx={{ mt: 2 }}>
        <TextField label="API Key" fullWidth />
      </Box>
      <Box sx={{ mt: 2 }}>
        <FormControlLabel control={<Switch />} label="Dark Mode" />
      </Box>
    </Box>
  );
};

export default SettingsPage;
