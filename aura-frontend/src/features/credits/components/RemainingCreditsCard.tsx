import { Card, CardContent, Typography, Box, Button } from '@mui/material';
import { AccountBalanceWallet } from '@mui/icons-material';

interface RemainingCreditsCardProps {
  balance: number;
}

const RemainingCreditsCard = ({ balance }: RemainingCreditsCardProps) => {
  return (
    <Card sx={{ height: '100%' }}>
      <CardContent>
        <Typography variant="h6" gutterBottom>
          Remaining Credits
        </Typography>
        <Box sx={{ display: 'flex', alignItems: 'center', my: 2 }}>
          <AccountBalanceWallet color="primary" sx={{ fontSize: 40, mr: 2 }} />
          <Typography variant="h3">{balance}</Typography>
        </Box>
        <Button variant="contained" fullWidth>
          Recharge Credits
        </Button>
      </CardContent>
    </Card>
  );
};

export default RemainingCreditsCard;
