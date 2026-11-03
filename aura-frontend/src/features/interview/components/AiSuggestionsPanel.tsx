import { Paper, Typography, List, ListItem, ListItemIcon, ListItemText } from '@mui/material';
import { CheckCircleOutline } from '@mui/icons-material';

interface AiSuggestionsPanelProps {
  suggestions: string[];
}

const AiSuggestionsPanel = ({ suggestions }: AiSuggestionsPanelProps) => {
  return (
    <Paper elevation={3} sx={{ p: 2, height: '100%', overflowY: 'auto' }}>
      <Typography variant="h6" gutterBottom>
        AI Suggestions
      </Typography>
      <List>
        {suggestions.length > 0 ? (
          suggestions.map((suggestion, index) => (
            <ListItem key={index}>
              <ListItemIcon>
                <CheckCircleOutline color="primary" />
              </ListItemIcon>
              <ListItemText primary={suggestion} />
            </ListItem>
          ))
        ) : (
          <Typography variant="body2" color="text.secondary">
            Suggestions will appear here...
          </Typography>
        )}
      </List>
    </Paper>
  );
};

export default AiSuggestionsPanel;
