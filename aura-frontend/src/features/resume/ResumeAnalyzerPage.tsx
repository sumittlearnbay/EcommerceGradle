import { useState } from 'react';
import {
  Box,
  Button,
  Paper,
  Typography,
  Grid,
  Chip,
  LinearProgress,
  Alert,
} from '@mui/material';
import { UploadFile } from '@mui/icons-material';

const ResumeAnalyzerPage = () => {
  const [resumeFile, setResumeFile] = useState<File | null>(null);
  const [isAnalyzing, setIsAnalyzing] = useState(false);
  const [analysisResult, setAnalysisResult] = useState<{
    score: number;
    skills: string[];
    recommendations: string[];
  } | null>(null);
  const [error, setError] = useState<string | null>(null);

  const handleFileChange = (event: React.ChangeEvent<HTMLInputElement>) => {
    const file = event.target.files?.[0];
    if (file) {
      setResumeFile(file);
      setAnalysisResult(null);
      setError(null);
    }
  };

  const handleAnalyze = () => {
    if (!resumeFile) {
      setError('Please upload a resume file first.');
      return;
    }
    setIsAnalyzing(true);
    setError(null);

    // Simulate API call and analysis
    setTimeout(() => {
      setAnalysisResult({
        score: 85,
        skills: ['React', 'TypeScript', 'Node.js', 'Material-UI', 'Problem Solving'],
        recommendations: [
          'Highlight your experience with state management libraries.',
          'Add more detail to your project descriptions.',
        ],
      });
      setIsAnalyzing(false);
    }, 2000);
  };

  return (
    <Box>
      <Typography variant="h4" gutterBottom>
        Resume Analyzer
      </Typography>
      <Paper sx={{ p: 3 }}>
        <Grid container spacing={3}>
          <Grid item xs={12}>
            <Typography variant="h6">Upload Your Resume</Typography>
            <Button
              variant="contained"
              component="label"
              startIcon={<UploadFile />}
              sx={{ mt: 1 }}
            >
              Select File
              <input type="file" hidden onChange={handleFileChange} accept=".pdf,.doc,.docx" />
            </Button>
            {resumeFile && (
              <Typography sx={{ mt: 1 }}>Selected: {resumeFile.name}</Typography>
            )}
          </Grid>
          <Grid item xs={12}>
            <Button
              variant="contained"
              color="primary"
              onClick={handleAnalyze}
              disabled={!resumeFile || isAnalyzing}
            >
              {isAnalyzing ? 'Analyzing...' : 'Analyze Resume'}
            </Button>
          </Grid>
          {error && (
            <Grid item xs={12}>
              <Alert severity="error">{error}</Alert>
            </Grid>
          )}
          {isAnalyzing && (
            <Grid item xs={12}>
              <LinearProgress />
            </Grid>
          )}
          {analysisResult && (
            <>
              <Grid item xs={12} md={6}>
                <Typography variant="h6">Resume Score</Typography>
                <Box sx={{ display: 'flex', alignItems: 'center', mt: 1 }}>
                  <Typography variant="h2" color="primary" sx={{ mr: 2 }}>
                    {analysisResult.score}%
                  </Typography>
                  <Box sx={{ width: '100%' }}>
                    <LinearProgress variant="determinate" value={analysisResult.score} />
                  </Box>
                </Box>
              </Grid>
              <Grid item xs={12} md={6}>
                <Typography variant="h6">Extracted Skills</Typography>
                <Box sx={{ mt: 1 }}>
                  {analysisResult.skills.map((skill) => (
                    <Chip key={skill} label={skill} sx={{ mr: 1, mb: 1 }} />
                  ))}
                </Box>
              </Grid>
              <Grid item xs={12}>
                <Typography variant="h6">Recommendations</Typography>
                <ul>
                  {analysisResult.recommendations.map((rec, index) => (
                    <li key={index}>
                      <Typography>{rec}</Typography>
                    </li>
                  ))}
                </ul>
              </Grid>
            </>
          )}
        </Grid>
      </Paper>
    </Box>
  );
};

export default ResumeAnalyzerPage;
