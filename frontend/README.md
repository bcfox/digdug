# Frontend - Angular AI Chat Interface

## Setup

1. Install dependencies:
```bash
npm install
```

2. Start development server:
```bash
npm start
```

The application will be available at `http://localhost:4200`

## Development

This project uses Angular 18+ with standalone components.

### Key Features

- Standalone components (no NgModule required)
- Reactive forms
- HTTP client for API communication
- Modern CSS with animations
- Responsive design

### Project Structure

```
src/
├── app/
│   ├── app.component.ts      # Main component
│   ├── app.component.html    # Template
│   ├── app.component.css     # Styles
│   └── chat.service.ts       # API service
├── main.ts                    # Bootstrap
├── index.html                 # HTML entry
└── styles.css                 # Global styles
```

## Build

```bash
npm run build
```

Build artifacts will be in `dist/` directory.

## Configuration

To change the API URL, edit `src/app/chat.service.ts`:

```typescript
private apiUrl = 'http://localhost:8000/api';
```
