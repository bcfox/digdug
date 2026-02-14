# AI Chat Application

A full-stack AI chat application with an Angular frontend and FastAPI backend, powered by Claude AI.

## Features

- 💬 Real-time chat interface similar to ChatGPT/Claude
- 🤖 Multiple Claude model selection (Opus, Sonnet, Haiku)
- 🎨 Modern, responsive UI
- ⚡ Fast API responses with FastAPI
- 🔄 Message history management
- 📱 Mobile-friendly design

## Architecture

### Backend (FastAPI + Python)
- RESTful API endpoints
- Anthropic Claude AI integration
- CORS enabled for local development
- Async request handling

### Frontend (Angular)
- Standalone components (Angular 18+)
- Reactive forms
- HTTP client for API communication
- Modern CSS with animations

## Prerequisites

- Python 3.9+
- Node.js 18+ and npm
- Anthropic API key ([Get one here](https://console.anthropic.com/))

## Setup Instructions

### 1. Backend Setup

```bash
cd backend

# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Create .env file from example
cp .env.example .env

# Edit .env and add your Anthropic API key
# ANTHROPIC_API_KEY=your_actual_api_key_here
```

### 2. Frontend Setup

```bash
cd frontend

# Install dependencies
npm install
```

### 3. Running the Application

#### Start Backend (Terminal 1)
```bash
cd backend
source venv/bin/activate  # or venv\Scripts\activate on Windows
python main.py
```

Backend will run on `http://localhost:8000`

#### Start Frontend (Terminal 2)
```bash
cd frontend
npm start
```

Frontend will run on `http://localhost:4200`

### 4. Access the Application

Open your browser and navigate to `http://localhost:4200`

## API Endpoints

### POST `/api/chat`
Send a chat message and receive AI response

**Request Body:**
```json
{
  "messages": [
    {
      "role": "user",
      "content": "Hello, how are you?"
    }
  ],
  "model": "claude-sonnet-4-5-20250929",
  "max_tokens": 1024
}
```

**Response:**
```json
{
  "message": {
    "role": "assistant",
    "content": "I'm doing well, thank you for asking!",
    "timestamp": "2024-02-14T10:30:00.000Z"
  },
  "usage": {
    "input_tokens": 15,
    "output_tokens": 12
  }
}
```

### GET `/api/models`
Get list of available AI models

**Response:**
```json
{
  "models": [
    {
      "id": "claude-sonnet-4-5-20250929",
      "name": "Claude Sonnet 4.5",
      "description": "Smart, efficient model for everyday use"
    }
  ]
}
```

## Project Structure

```
ai-chat-app/
├── backend/
│   ├── main.py              # FastAPI application
│   ├── requirements.txt     # Python dependencies
│   └── .env.example         # Environment variables template
│
└── frontend/
    ├── src/
    │   ├── app/
    │   │   ├── app.component.ts       # Main component logic
    │   │   ├── app.component.html     # Main component template
    │   │   ├── app.component.css      # Main component styles
    │   │   └── chat.service.ts        # API service
    │   ├── main.ts                     # Application bootstrap
    │   ├── index.html                  # HTML entry point
    │   └── styles.css                  # Global styles
    ├── angular.json                    # Angular configuration
    ├── package.json                    # Node dependencies
    └── tsconfig.json                   # TypeScript configuration
```

## Available Models

1. **Claude Opus 4.5** - Most capable model for complex tasks
2. **Claude Sonnet 4.5** - Smart, efficient model for everyday use (default)
3. **Claude Haiku 4.5** - Fast and efficient for simple tasks

## Development

### Backend Development
- API runs with auto-reload enabled
- API documentation available at `http://localhost:8000/docs`

### Frontend Development
- Angular dev server with hot reload
- Component-based architecture
- TypeScript for type safety

## Customization

### Changing API URL
Edit `frontend/src/app/chat.service.ts`:
```typescript
private apiUrl = 'http://your-backend-url/api';
```

### Styling
Modify `frontend/src/app/app.component.css` for custom styling

### Models
Add or modify models in `backend/main.py` in the `/api/models` endpoint

## Troubleshooting

### CORS Issues
Ensure backend CORS settings include your frontend URL in `backend/main.py`

### API Key Issues
- Verify your Anthropic API key is valid
- Check `.env` file is in the backend directory
- Ensure environment variable is loaded

### Connection Refused
- Verify both frontend and backend are running
- Check correct ports (8000 for backend, 4200 for frontend)

## License

MIT

## Contributing

Pull requests are welcome! Please feel free to submit issues and enhancement requests.
