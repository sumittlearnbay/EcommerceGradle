import { Box, Typography } from '@mui/material';

const RecordingIndicator = ({ isRecording }: { isRecording: boolean }) => {
  return (
    <Box sx={{ display: 'flex', alignItems: 'center' }}>
      <Box
        sx={{
          width: 10,
          height: 10,
          borderRadius: '50%',
          backgroundColor: isRecording ? 'red' : 'gray',
          mr: 1,
        }}
      />
      <Typography>{isRecording ? 'Recording' : 'Not Recording'}</Typography>
    </Box>
  );
};

export default RecordingIndicator;
