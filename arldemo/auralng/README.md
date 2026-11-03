# Auralng Interview Assistant

This repository contains the source code for the Auralng Interview Assistant, a Windows application designed to help users during technical interviews. The application provides real-time transcription of interview questions, generates answers using various AI providers, and offers a suite of tools to streamline the interview process.

## Features

- **Real-time Transcription**: Captures audio from the microphone and transcribes it in real time.
- **AI-Powered Answers**: Sends transcribed questions to a selected AI model and streams the response.
- **Multi-Provider Support**: Integrates with multiple AI providers through a common interface.
- **Conversation History**: Stores a log of all questions and answers for later review.
- **Global Keyboard Shortcuts**: Allows users to open and hide the assistant with a single keystroke.
- **Customizable UI**: Features a transparent, always-on-top overlay that can be adjusted to fit any workflow.

## Architecture

The project is divided into two main components: a **backend** powered by Python and FastAPI and a **frontend** built with React and Electron.

### Backend

The backend is responsible for the following:

- **API Endpoints**: Exposes a RESTful API for managing AI providers, conversation history, and settings.
- **WebSocket Communication**: Provides real-time communication with the frontend for transcription and AI responses.
- **AI Provider Integration**: Implements a modular plugin architecture for connecting to different AI services.

### Frontend

The frontend is responsible for the following:

- **User Interface**: Renders the main application window, settings page, and other UI components.
- **Real-time Updates**: Displays real-time transcriptions and AI-generated answers.
- **Desktop Integration**: Packages the application as a native Windows executable using Electron.

## Getting Started

To get started with the Auralng Interview Assistant, you'll need to have Python, Node.js, and npm installed on your system.

### Installation

1. **Clone the repository**:
   ```bash
   git clone https://github.com/your-username/auralng-interview-assistant.git
   ```
2. **Install backend dependencies**:
   ```bash
   pip install -r backend/requirements.txt
   ```
3. **Install frontend dependencies**:
   ```bash
   cd frontend && npm install
   ```

### Configuration

1. **Create a `.env` file** in the `backend` directory and add your API keys for the AI providers:
   ```env
   OPENAI_API_KEY=your_openai_api_key
   ANTHROPIC_API_KEY=your_anthropic_api_key
   GOOGLE_API_KEY=your_google_api_key
   ```

### Running the Application

1. **Start the backend server**:
   ```bash
   uvicorn backend.main:app --reload
   ```
2. **Start the frontend application**:
   ```bash
   cd frontend && npm run electron:start
   ```

## Building for Production

To build the application for production, run the following command in the `frontend` directory:

```bash
npm run dist
```

This will create a Windows executable in the `frontend/dist` directory.

## Contributing

Contributions are welcome! If you'd like to contribute to the project, please fork the repository and submit a pull request.
