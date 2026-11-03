export {};

declare global {
  interface Window {
    electronAPI: {
      toggleFloatingWindow: () => void;
      setAlwaysOnTop: (isAlwaysOnTop: boolean) => void;
    };
  }
}
