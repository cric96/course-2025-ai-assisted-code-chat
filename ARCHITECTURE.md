# Architecture Overview

## System Design

The application follows a simple file-based architecture with minimal dependencies, designed for quick deployment and easy maintenance.

### Core Components

**Storage Layer**
- JSON file-based persistence for boards, tasks, and users
- Simple file I/O operations with atomic writes
- Directory structure: `/data/boards/`, `/data/users/`

**Authentication Layer**
- Lightweight session-based authentication
- No complex OAuth or JWT implementation
- Session tokens stored in cookies with 24h expiration
- User credentials hashed with bcrypt

**API Layer**
- RESTful endpoints for board operations
- Express.js middleware for session validation
- CORS enabled for frontend flexibility

**Frontend**
- Single-page application with vanilla JavaScript
- Real-time updates via polling (every 5 seconds)
- Local state management

### Data Flow

1. User authenticates → Session token generated
2. Client requests board data → Server validates session
3. Server reads JSON files → Returns board state
4. Client modifies board → POST/PUT to server
5. Server validates → Updates JSON file → Confirms to client

### File Structure

/src
/routes # API endpoints
/models # Data structures
/middleware # Auth and validation
/utils # File I/O helpers
/data
/boards # Board JSON files
/users # User data
/frontend # Static assets