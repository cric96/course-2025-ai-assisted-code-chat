# Product Documentation

## Overview

A collaborative board management application for teams to organize tasks, track progress, and coordinate work. Designed for simplicity and immediate productivity.

## Core Features

### Board Management
- Create multiple boards for different projects
- Each board contains columns (e.g., "To Do", "In Progress", "Done")
- Drag-and-drop cards between columns
- Archive completed boards

### Task Cards
- Title, description, and assignee
- Due dates and priority levels (Low/Medium/High)
- Color-coded labels for categorization
- Attachment support (links only, no file uploads initially)

### User Management
- Simple registration with email and password
- User profiles with display name and avatar URL
- Invite collaborators to specific boards
- Two roles: Owner (full access) and Member (can edit cards)

### Collaboration
- See who's viewing the board (active users indicator)
- Activity log showing recent changes
- @mention users in card comments
- Email notifications for assignments (optional)

## User Workflows

### Creating a New Board
1. Click "New Board" button
2. Enter board name and optional description
3. Choose default columns or customize
4. Invite team members by email
5. Start adding cards

### Managing Tasks
1. Click "Add Card" in any column
2. Fill in task details
3. Assign to team member
4. Set due date if needed
5. Move card across columns as work progresses

### Team Collaboration
1. Open board to see all tasks
2. Filter by assignee, label, or due date
3. Click card to add comments
4. Update status by dragging to new column
5. Check activity log for recent changes

## Technical Limitations

- Maximum 10 boards per user
- 100 cards per board
- No real-time WebSocket updates (5-second polling)
- No file attachments (links only)
- Sessions expire after 24 hours
- No mobile app (responsive web only)

## Future Enhancements (Not in v1)

- Real-time collaboration with WebSockets
- Advanced search and filtering
- Custom fields for cards
- Time tracking
- Integration with calendar apps
- Mobile native apps
