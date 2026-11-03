import { useState, useEffect } from 'react';
import {
  Box,
  Typography,
  Button,
  TextField,
  Select,
  MenuItem,
  FormControl,
  InputLabel,
  Table,
  TableBody,
  TableCell,
  TableContainer,
  TableHead,
  TableRow,
  Paper,
  IconButton,
  Chip,
  CircularProgress,
  Alert,
} from '@mui/material';
import { Edit, Delete, CheckCircle, Cancel, PlayCircleFilled } from '@mui/icons-material';
import api from '@/services/api';

interface ProviderConfig {
  id: string;
  provider: string;
  baseUrl?: string;
  model?: string;
  isActive: boolean;
}

const providerOptions = [
  "openai", "gemini", "claude", "groq", "openrouter", "deepseek", 
  "cohere", "mistral", "together", "perplexity", "ollama", "lm studio", "azure openai"
];

const ProviderManager = () => {
  const [configs, setConfigs] = useState<ProviderConfig[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');

  // Form state
  const [provider, setProvider] = useState('');
  const [apiKey, setApiKey] = useState('');
  const [baseUrl, setBaseUrl] = useState('');
  const [model, setModel] = useState('');

  const fetchConfigs = async () => {
    try {
      setLoading(true);
      const response = await api.get('/providers');
      setConfigs(response.data);
    } catch (err) {
      setError('Failed to fetch provider configurations.');
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchConfigs();
  }, []);

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    setError('');
    try {
      await api.post('/providers', { provider, apiKey, baseUrl, model });
      // Reset form and refetch
      setProvider('');
      setApiKey('');
      setBaseUrl('');
      setModel('');
      fetchConfigs();
    } catch (err) {
      setError('Failed to save provider.');
    }
  };

  const handleActivate = async (id: string) => {
    try {
      await api.post(`/providers/${id}/activate`);
      fetchConfigs();
    } catch (err) {
      setError('Failed to activate provider.');
    }
  };

  const handleDelete = async (id: string) => {
    try {
      await api.delete(`/providers/${id}`);
      fetchConfigs();
    } catch (err) {
      setError('Failed to delete provider.');
    }
  };

  return (
    <Box>
      <Typography variant="h6" gutterBottom>AI Provider Management</Typography>
      {error && <Alert severity="error" sx={{ mb: 2 }}>{error}</Alert>}
      
      <Paper component="form" onSubmit={handleSubmit} sx={{ p: 2, mb: 3 }}>
        <Grid container spacing={2}>
          <Grid item xs={12} sm={6}>
            <FormControl fullWidth>
              <InputLabel>Provider</InputLabel>
              <Select value={provider} label="Provider" onChange={(e) => setProvider(e.target.value)} required>
                {providerOptions.map(p => <MenuItem key={p} value={p}>{p}</MenuItem>)}
              </Select>
            </FormControl>
          </Grid>
          <Grid item xs={12} sm={6}>
            <TextField fullWidth label="Model Name (e.g., gpt-4o, llama3)" value={model} onChange={(e) => setModel(e.target.value)} />
          </Grid>
          <Grid item xs={12}>
            <TextField fullWidth type="password" label="API Key (will be encrypted)" value={apiKey} onChange={(e) => setApiKey(e.target.value)} />
          </Grid>
          <Grid item xs={12}>
            <TextField fullWidth label="Base URL (optional, for local models like Ollama)" value={baseUrl} onChange={(e) => setBaseUrl(e.target.value)} />
          </Grid>
          <Grid item xs={12}>
            <Button type="submit" variant="contained">Add Provider</Button>
          </Grid>
        </Grid>
      </Paper>

      <TableContainer component={Paper}>
        <Table>
          <TableHead>
            <TableRow>
              <TableCell>Active</TableCell>
              <TableCell>Provider</TableCell>
              <TableCell>Model</TableCell>
              <TableCell>Base URL</TableCell>
              <TableCell align="right">Actions</TableCell>
            </TableRow>
          </TableHead>
          <TableBody>
            {loading ? (
              <TableRow><TableCell colSpan={5} align="center"><CircularProgress /></TableCell></TableRow>
            ) : (
              configs.map((config) => (
                <TableRow key={config.id}>
                  <TableCell>
                    {config.isActive ? <Chip icon={<CheckCircle />} label="Active" color="success" size="small" /> : null}
                  </TableCell>
                  <TableCell>{config.provider}</TableCell>
                  <TableCell>{config.model || 'default'}</TableCell>
                  <TableCell>{config.baseUrl || 'default'}</TableCell>
                  <TableCell align="right">
                    {!config.isActive && (
                      <Button size="small" onClick={() => handleActivate(config.id)} startIcon={<PlayCircleFilled />}>Activate</Button>
                    )}
                    <IconButton size="small" disabled><Edit /></IconButton>
                    <IconButton size="small" onClick={() => handleDelete(config.id)}><Delete /></IconButton>
                  </TableCell>
                </TableRow>
              ))
            )}
          </TableBody>
        </Table>
      </TableContainer>
    </Box>
  );
};

export default ProviderManager;
