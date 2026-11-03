import {
  Box,
  Typography,
  Paper,
  Grid,
  TextField,
  FormControlLabel,
  Switch,
  Button,
} from '@mui/material';
import { useTheme } from '@/hooks/useTheme';
import { useAuth } from '@/hooks/useAuth';

const SettingsPage = () => {
  const { mode, toggleTheme } = useTheme();
  const { user } = useAuth();

  return (
    <Box>
      <Typography variant="h4" gutterBottom>
        Settings
      </Typography>
      <Paper sx={{ p: 3 }}>
        <Grid container spacing={3}>
          <Grid item xs={12}>
            <Typography variant="h6">Profile Settings</Typography>
            <TextField
              label="Name"
              defaultValue={user?.name}
              variant="outlined"
              fullWidth
              sx={{ mt: 2 }}
            />
            <TextField
              label="Email"
              defaultValue={user?.email}
              variant="outlined"
              fullWidth
              disabled
              sx={{ mt: 2 }}
            />
          </Grid>
          <Grid item xs={12}>
            <Typography variant="h6">Theme Settings</Typography>
            <FormControlLabel
              control={<Switch checked={mode === 'dark'} onChange={toggleTheme} />}
              label="Dark Mode"
            />
          </Grid>
          <Grid item xs={12}>
            <Typography variant="h6">API Key Management</Typography>
            <TextField
              label="API Key"
              defaultValue="******************"
              variant="outlined"
              fullWidth
              disabled
              sx={{ mt: 2 }}
            />
            <Button variant="contained" sx={{ mt: 1 }}>
              Generate New Key
            </Button>
          </Grid>
        </Grid>
      </Paper>
    </Box>
  );
};

export default SettingsPage;
