import { useState } from 'react';
import { Grid, Box } from '@mui/material';
import LiveTranscriptPanel from './components/LiveTranscriptPanel';
import AiSuggestionsPanel from './components/AiSuggestionsPanel';
import ControlsPanel from './components/ControlsPanel';
import MicrophoneStatus from './components/MicrophoneStatus';
import ConfidenceIndicator from './components/ConfidenceIndicator';
import QuestionDetection from './components/QuestionDetection';

const InterviewAssistantPage = () => {
  const [isInterviewing, setIsInterviewing] = useState(false);
  const [isListening, setIsListening] = useState(false);
  const [transcript, setTranscript] = useState('');
  const [suggestions, setSuggestions] = useState<string[]>([]);
  const [confidence, setConfidence] = useState(0);
  const [currentQuestion, setCurrentQuestion] = useState<string | null>(null);

  const handleStart = () => {
    setIsInterviewing(true);
    setIsListening(true);
    // Dummy data for demonstration
    setTranscript('Interviewer: Tell me about a time you faced a challenge.\n');
    setSuggestions(['Talk about the STAR method.', 'Mention a specific project.']);
    setConfidence(75);
    setCurrentQuestion('Tell me about a time you faced a challenge.');
  };

  const handleStop = () => {
    setIsInterviewing(false);
    setIsListening(false);
    setTranscript('');
    setSuggestions([]);
    setConfidence(0);
    setCurrentQuestion(null);
  };

  const handlePause = () => {
    setIsListening(!isListening);
  };

  return (
    <Box sx={{ flexGrow: 1 }}>
      <Grid container spacing={2} sx={{ height: 'calc(100vh - 100px)' }}>
        <Grid item xs={12} md={8}>
          <LiveTranscriptPanel transcript={transcript} />
        </Grid>
        <Grid item xs={12} md={4}>
          <AiSuggestionsPanel suggestions={suggestions} />
        </Grid>
        <Grid item xs={12}>
          <QuestionDetection currentQuestion={currentQuestion} />
        </Grid>
      </Grid>
      <Box
        sx={{
          position: 'fixed',
          bottom: 0,
          left: 0,
          right: 0,
          p: 1,
          bgcolor: 'background.paper',
          borderTop: '1px solid',
          borderColor: 'divider',
          display: 'flex',
          justifyContent: 'space-around',
          alignItems: 'center',
        }}
      >
        <MicrophoneStatus isListening={isListening} />
        <ControlsPanel
          isInterviewing={isInterviewing}
          onStart={handleStart}
          onStop={handleStop}
          onPause={handlePause}
        />
        <ConfidenceIndicator value={confidence} />
      </Box>
    </Box>
  );
};

export default InterviewAssistantPage;
