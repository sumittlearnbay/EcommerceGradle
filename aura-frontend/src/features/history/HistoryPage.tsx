import { useState } from 'react';
import {
  Box,
  Typography,
  Paper,
  TextField,
  InputAdornment,
  Table,
  TableBody,
  TableCell,
  TableContainer,
  TableHead,
  TableRow,
  TablePagination,
  IconButton,
} from '@mui/material';
import { Search, Visibility } from '@mui/icons-material';
import { InterviewSession } from '@/types';

// Mock data for demonstration
const mockSessions: InterviewSession[] = [
  { id: '1', userId: '1', date: '2023-10-26T10:00:00Z', transcript: '...', score: 88 },
  { id: '2', userId: '1', date: '2023-10-24T14:30:00Z', transcript: '...', score: 76 },
  { id: '3', userId: '1', date: '2023-10-22T09:00:00Z', transcript: '...', score: 92 },
];

const HistoryPage = () => {
  const [sessions] = useState<InterviewSession[]>(mockSessions);
  const [page, setPage] = useState(0);
  const [rowsPerPage, setRowsPerPage] = useState(5);
  const [filter, setFilter] = useState('');

  const handleChangePage = (event: unknown, newPage: number) => {
    setPage(newPage);
  };

  const handleChangeRowsPerPage = (event: React.ChangeEvent<HTMLInputElement>) => {
    setRowsPerPage(parseInt(event.target.value, 10));
    setPage(0);
  };

  const filteredSessions = sessions.filter((session) =>
    new Date(session.date).toLocaleDateString().includes(filter)
  );

  return (
    <Box>
      <Typography variant="h4" gutterBottom>
        Interview History
      </Typography>
      <Paper sx={{ p: 2 }}>
        <TextField
          fullWidth
          placeholder="Search by date..."
          variant="outlined"
          value={filter}
          onChange={(e) => setFilter(e.target.value)}
          InputProps={{
            startAdornment: (
              <InputAdornment position="start">
                <Search />
              </InputAdornment>
            ),
          }}
        />
        <TableContainer>
          <Table sx={{ minWidth: 650 }} aria-label="interview history table">
            <TableHead>
              <TableRow>
                <TableCell>Date</TableCell>
                <TableCell align="right">Score</TableCell>
                <TableCell align="right">Actions</TableCell>
              </TableRow>
            </TableHead>
            <TableBody>
              {filteredSessions
                .slice(page * rowsPerPage, page * rowsPerPage + rowsPerPage)
                .map((session) => (
                  <TableRow key={session.id}>
                    <TableCell component="th" scope="row">
                      {new Date(session.date).toLocaleString()}
                    </TableCell>
                    <TableCell align="right">{session.score}%</TableCell>
                    <TableCell align="right">
                      <IconButton
                        onClick={() => {
                          /* Navigate to session detail view */
                        }}
                      >
                        <Visibility />
                      </IconButton>
                    </TableCell>
                  </TableRow>
                ))}
            </TableBody>
          </Table>
        </TableContainer>
        <TablePagination
          rowsPerPageOptions={[5, 10, 25]}
          component="div"
          count={filteredSessions.length}
          rowsPerPage={rowsPerPage}
          page={page}
          onPageChange={handleChangePage}
          onRowsPerPageChange={handleChangeRowsPerPage}
        />
      </Paper>
    </Box>
  );
};

export default HistoryPage;
