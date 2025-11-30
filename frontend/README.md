# Frontend - Parking & Guard Monitoring Dashboard

React + TypeScript dashboard for the Parking & Guard Monitoring System.

## Quick Start

### Install Dependencies
```bash
npm install
```

### Development Server
```bash
npm run dev
```

Dashboard will be available at `http://localhost:5173`

### Build for Production
```bash
npm run build
```

### Preview Production Build
```bash
npm run preview
```

## Project Structure

```
frontend/
├── src/
│   ├── App.tsx              # Main application component
│   ├── main.tsx             # Application entry point
│   ├── api.ts               # API client for backend communication
│   ├── types.ts             # TypeScript type definitions
│   ├── index.css            # Global styles
│   └── components/          # React components
│       ├── StatisticsCards.tsx
│       ├── CurrentVehicles.tsx
│       ├── ParkingHistory.tsx
│       ├── GuardMonitoring.tsx
│       └── AlertsPanel.tsx
├── index.html               # HTML template
├── package.json             # Dependencies and scripts
├── vite.config.ts           # Vite configuration
├── tailwind.config.js       # Tailwind CSS configuration
└── tsconfig.json            # TypeScript configuration
```

## Features

- **Real-time Dashboard** - Auto-refreshes every 10 seconds
- **Vehicle Management** - View current vehicles and history
- **Guard Monitoring** - Track guard activity and status
- **Alert System** - View and resolve system alerts
- **Video Upload** - Process video files for license plate detection
- **Statistics** - Real-time system statistics

## API Configuration

The frontend connects to the backend API at `http://localhost:8000/api`.

To change the API URL, edit `src/api.ts`:
```typescript
const API_BASE_URL = 'http://localhost:8000/api';
```

## Development

### Tech Stack
- **React 18** - UI framework
- **TypeScript** - Type safety
- **Vite** - Build tool and dev server
- **Tailwind CSS** - Styling
- **Lucide React** - Icons

### Available Scripts

- `npm run dev` - Start development server
- `npm run build` - Build for production
- `npm run preview` - Preview production build
- `npm run lint` - Run ESLint
- `npm run typecheck` - Type check without building

## Performance Optimizations

- Progressive loading (critical data first)
- API request timeouts (10 seconds)
- Non-blocking UI updates
- Error handling with fallbacks

See `../PERFORMANCE_OPTIMIZATIONS.md` for details.

## Troubleshooting

### Connection Errors
- Make sure backend is running on `http://localhost:8000`
- Check browser console for errors
- Verify CORS is enabled in backend

### Build Errors
- Clear `node_modules` and reinstall: `rm -rf node_modules && npm install`
- Check Node.js version (16+ required)
- Verify all dependencies are installed

### Type Errors
- Run `npm run typecheck` to see all type errors
- Check `tsconfig.json` configuration

## Backend Integration

The frontend expects the backend to be running and accessible at:
- Base URL: `http://localhost:8000`
- API Base: `http://localhost:8000/api`

See `../backend/README.md` for backend setup.

