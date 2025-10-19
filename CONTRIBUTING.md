# Contributing Guidelines

## Development Setup

1. Clone repository: `git clone [repo-url]`
2. Install dependencies: `npm install`
3. Copy `.env.example` to `.env` and configure
4. Run development server: `npm run dev`
5. Access at `http://localhost:3000`

## Code Style

- Use ES6+ features
- 2-space indentation
- Semicolons required
- ESLint configuration included
- Run `npm run lint` before committing

## Git Workflow

- Create feature branch from `main`: `git checkout -b feature/your-feature`
- Make atomic commits with clear messages
- Keep commits focused on single changes
- Push branch and open Pull Request
- Wait for code review before merging

## Testing

- Write unit tests for new functions in `/src/utils`
- Test API endpoints with provided Postman collection
- Manual testing checklist in `/docs/testing.md`
- Run tests: `npm test`

## Pull Request Guidelines

- Describe what the PR does and why
- Reference related issues: "Fixes #123"
- Ensure all tests pass
- Update documentation if needed
- Add screenshots for UI changes

## Project Structure Rules

- Keep routes thin, logic in models
- No business logic in frontend
- Validate all inputs on server-side
- Use async/await, not callbacks
- Handle errors gracefully with try/catch

## Security Best Practices

- Never commit credentials or tokens
- Sanitize user inputs
- Use parameterized queries (when DB added)
- Hash passwords before storage
- Validate sessions on every request
