import { Button } from '@mui/material';
import { Download } from '@mui/icons-material';
import { useInstallPWA } from '@/hooks/useInstallPWA';

const InstallPWAButton = () => {
  const { isInstallable, triggerInstall } = useInstallPWA();

  if (!isInstallable) {
    return null;
  }

  return (
    <Button
      color="inherit"
      startIcon={<Download />}
      onClick={triggerInstall}
      sx={{ mr: 1 }}
    >
      Install App
    </Button>
  );
};

export default InstallPWAButton;
