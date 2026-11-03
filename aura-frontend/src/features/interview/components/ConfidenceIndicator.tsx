import { Box, CircularProgress, Typography } from '@mui/material';

interface ConfidenceIndicatorProps {
  value: number;
}

const ConfidenceIndicator = ({ value }: ConfidenceIndicatorProps) => {
  return (
    <Box sx={{ position: 'relative', display: 'inline-flex', flexDirection: 'column', alignItems: 'center' }}>
      <Typography variant="h6" component="div" color="text.secondary" sx={{ mb: 1 }}>
        Confidence
      </Typography>
      <Box sx={{ position: 'relative', display: 'inline-flex' }}>
        <CircularProgress variant="determinate" value={value} size={80} />
        <Box
          sx={{
            top: 0,
            left: 0,
            bottom: 0,
            right: 0,
            position: 'absolute',
            display: 'flex',
            alignItems: 'center',
            justifyContent: 'center',
          }}
        >
          <Typography variant="caption" component="div" color="text.secondary">
            {`${Math.round(value)}%`}
          </Typography>
        </Box>
      </Box>
    </Box>
  );
};

export default ConfidenceIndicator;
