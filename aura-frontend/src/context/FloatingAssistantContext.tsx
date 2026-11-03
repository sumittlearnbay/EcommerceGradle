import { createContext, useState, ReactNode, useEffect, useContext } from 'react';

type AssistantMode = 'compact' | 'assistant' | 'full';

interface Position {
  x: number;
  y: number;
}

interface Size {
  width: number;
  height: number;
}

interface FloatingAssistantContextType {
  mode: AssistantMode;
  position: Position;
  size: Size;
  setMode: (mode: AssistantMode) => void;
  setPosition: (position: Position) => void;
  setSize: (size: Size) => void;
}

const defaultState: FloatingAssistantContextType = {
  mode: 'compact',
  position: { x: window.innerWidth - 100, y: window.innerHeight - 100 },
  size: { width: 350, height: 500 },
  setMode: () => {},
  setPosition: () => {},
  setSize: () => {},
};

export const FloatingAssistantContext = createContext<FloatingAssistantContextType>(defaultState);

const getInitialState = () => {
  try {
    const storedState = localStorage.getItem('floatingAssistantState');
    if (storedState) {
      const parsed = JSON.parse(storedState);
      // Basic validation
      if (parsed.position && parsed.size && parsed.mode) {
        return parsed;
      }
    }
  } catch (error) {
    console.error('Failed to parse floating assistant state from localStorage', error);
  }
  return {
    mode: 'compact',
    position: { x: window.innerWidth - 100, y: window.innerHeight - 100 },
    size: { width: 350, height: 500 },
  };
};

export const FloatingAssistantProvider = ({ children }: { children: ReactNode }) => {
  const initialState = getInitialState();
  const [mode, setMode] = useState<AssistantMode>(initialState.mode);
  const [position, setPosition] = useState<Position>(initialState.position);
  const [size, setSize] = useState<Size>(initialState.size);

  useEffect(() => {
    const stateToStore = JSON.stringify({ mode, position, size });
    localStorage.setItem('floatingAssistantState', stateToStore);
  }, [mode, position, size]);

  return (
    <FloatingAssistantContext.Provider
      value={{ mode, position, size, setMode, setPosition, setSize }}
    >
      {children}
    </FloatingAssistantContext.Provider>
  );
};

export const useFloatingAssistant = () => {
  const context = useContext(FloatingAssistantContext);
  if (context === undefined) {
    throw new Error('useFloatingAssistant must be used within a FloatingAssistantProvider');
  }
  return context;
};
