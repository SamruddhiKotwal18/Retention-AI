# RetentionAI Frontend

React + TypeScript + Vite frontend for churn analytics.

## Quick Start

```bash
npm install
npm run dev  # http://localhost:5173
```

## Stack

- React 19 + TypeScript
- Vite - Build tool
- React Router - Routing
- Axios - APIclient
- Tailwind CSS - Styling

## Features

- JWT authentication
- Protected routes
- Churn prediction interface
- Risk visualization
- Type-safe API

## Structure

```
src/
├── components/     # Reusable components
├── contexts/       # React Context (Auth)
├── pages/          # Login, Register, Dashboard
├── services/       # API client
└── types/          # TypeScript interfaces
```

## Scripts

- `npm run dev` - Development server
- `npm run build` - Production build
- `npm run preview` - Preview build

## Environment

Create `.env`:
```
VITE_API_BASE_URL=http://localhost:8000
```

Backend must be running at http://localhost:8000
