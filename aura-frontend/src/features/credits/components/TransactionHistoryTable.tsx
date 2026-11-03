import { Box, Typography } from '@mui/material';
import { DataGrid, GridColDef } from '@mui/x-data-grid';

interface Transaction {
  id: string;
  type: string;
  amount: number;
  description: string | null;
  createdAt: string;
}

interface TransactionHistoryTableProps {
  transactions: Transaction[];
}

const columns: GridColDef[] = [
  {
    field: 'createdAt',
    headerName: 'Date',
    width: 200,
    valueFormatter: (params) => new Date(params.value).toLocaleString(),
  },
  { field: 'type', headerName: 'Type', width: 150 },
  { field: 'description', headerName: 'Description', width: 300 },
  {
    field: 'amount',
    headerName: 'Amount',
    width: 120,
    align: 'right',
    headerAlign: 'right',
    renderCell: (params) => (
      <Typography color={params.value > 0 ? 'success.main' : 'error.main'}>
        {params.value}
      </Typography>
    ),
  },
];

const TransactionHistoryTable = ({ transactions }: TransactionHistoryTableProps) => {
  return (
    <Box sx={{ height: 400, width: '100%' }}>
      <DataGrid
        rows={transactions}
        columns={columns}
        pageSize={5}
        rowsPerPageOptions={[5]}
        disableSelectionOnClick
        autoHeight
      />
    </Box>
  );
};

export default TransactionHistoryTable;
