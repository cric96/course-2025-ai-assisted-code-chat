# Collaborative Board Management Application

A collaborative board management application for teams to organize tasks, track progress, and coordinate work. Built with Node.js and Express, using a file-based JSON storage system.

## Features

- **Board Management**: Create multiple boards with customizable columns
- **Task Cards**: Full-featured cards with assignments, due dates, and priorities
- **Team Collaboration**: Invite team members and track activity
- **Simple Authentication**: Email/password authentication with session management
- **Responsive Design**: Works on desktop, tablet, and mobile browsers

## Tech Stack

- **Backend**: Node.js, Express.js
- **Storage**: JSON file-based persistence
- **Authentication**: bcrypt password hashing, cookie-based sessions
- **Code Quality**: ESLint with ES6+ standards

## Prerequisites

- Node.js 18.x or higher
- npm 9.x or higher

## Installation

1. Clone the repository:
   ```bash
   git clone [repo-url]
   cd corse-ai-advanced
   ```

2. Install dependencies:
   ```bash
   npm install
   ```

3. Create environment configuration:
   ```bash
   cp .env.example .env
   ```

4. Update `.env` with your configuration:
   - Change `SESSION_SECRET` to a secure random string
   - Adjust other settings as needed

## Development

Start the development server with hot-reload:
```bash
npm run dev
```

The server will start on `http://localhost:3000`

## Production

Start the production server:
```bash
npm start
```

## Project Structure

```
corse-ai-advanced/
├── src/
│   ├── index.js           # Main application entry point
│   ├── routes/            # API route handlers
│   ├── models/            # Data models (Board, User)
│   ├── middleware/        # Express middleware (auth, validation)
│   └── utils/             # Utility functions (file I/O, helpers)
├── data/
│   ├── boards/            # Board JSON files
│   └── users/             # User JSON files
├── docs/
│   └── testing.md         # Manual testing checklist
├── .env.example           # Environment variable template
├── .eslintrc.json         # ESLint configuration
├── ARCHITECTURE.md        # System architecture documentation
├── CONTRIBUTING.md        # Development and contribution guidelines
├── PRODUCT.md             # Product features and requirements
└── package.json           # Project dependencies
```

## Available Scripts

- `npm start` - Start the production server
- `npm run dev` - Start development server with hot-reload
- `npm run lint` - Run ESLint to check code quality
- `npm test` - Run tests (to be implemented)

## API Endpoints

- `GET /health` - Health check endpoint
- `GET /api` - API information and available endpoints
- `/api/auth` - Authentication endpoints (to be implemented)
- `/api/boards` - Board management endpoints (to be implemented)
- `/api/users` - User management endpoints (to be implemented)

## Configuration

See `.env.example` for all available configuration options:

- `PORT` - Server port (default: 3000)
- `SESSION_SECRET` - Secret for session encryption
- `MAX_BOARDS_PER_USER` - Maximum boards per user (default: 10)
- `MAX_CARDS_PER_BOARD` - Maximum cards per board (default: 100)
- `SESSION_EXPIRY_HOURS` - Session expiration time (default: 24)

## Development Guidelines

Please read [CONTRIBUTING.md](CONTRIBUTING.md) for:
- Code style requirements
- Git workflow
- Testing guidelines
- Pull request process

## Architecture

See [ARCHITECTURE.md](ARCHITECTURE.md) for detailed information about:
- System design and components
- Data flow
- Storage layer
- Authentication approach

## Testing

Manual testing checklist is available in `docs/testing.md`

Run linter before committing:
```bash
npm run lint
```

## Limitations

- Maximum 10 boards per user
- Maximum 100 cards per board
- No real-time WebSocket updates (5-second polling)
- No file attachments (links only)
- Sessions expire after 24 hours
- Responsive web only (no native mobile apps)

## License

ISC

## Support

For questions or issues, please refer to the documentation or open an issue.
