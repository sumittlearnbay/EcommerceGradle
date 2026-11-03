const { contextBridge, ipcRenderer } = require('electron');

// Expose protected methods that allow the renderer process to use
// the ipcRenderer without exposing the entire object
contextBridge.exposeInMainWorld('electronAPI', {
  // Add any functions you want to expose to the renderer process here
  // For example, to handle events from the main process:
  // handleUpdate: (callback) => ipcRenderer.on('update-available', callback),
});
