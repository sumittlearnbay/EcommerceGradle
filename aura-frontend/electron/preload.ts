const { contextBridge, ipcRenderer } = require('electron');

contextBridge.exposeInMainWorld('electronAPI', {
  // Add any functions you want to expose to the renderer process here
  // Example: send a message to the main process
  // sendMessage: (message) => ipcRenderer.send('message-from-renderer', message),
});
