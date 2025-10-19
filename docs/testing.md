# Manual Testing Checklist

## Authentication
- [ ] User can register with email and password
- [ ] User can login with valid credentials
- [ ] User cannot login with invalid credentials
- [ ] Session persists across page refreshes
- [ ] Session expires after 24 hours
- [ ] User can logout

## Board Management
- [ ] User can create a new board
- [ ] User can view all their boards
- [ ] User can edit board name and description
- [ ] User can archive a board
- [ ] User cannot create more than 10 boards
- [ ] Board owner has full access
- [ ] Board members have edit access

## Task Cards
- [ ] User can create a card in any column
- [ ] User can edit card details
- [ ] User can drag card between columns
- [ ] User can assign card to team member
- [ ] User can set due date on card
- [ ] User can set priority level
- [ ] User can add labels to card
- [ ] User can add link attachments
- [ ] Board cannot exceed 100 cards

## Collaboration
- [ ] User can invite collaborators by email
- [ ] Active users indicator shows who's viewing
- [ ] Activity log shows recent changes
- [ ] User can @mention others in comments
- [ ] Email notifications work for assignments

## UI/UX
- [ ] Application is responsive on desktop
- [ ] Application is responsive on tablet
- [ ] Application is responsive on mobile
- [ ] Drag-and-drop works smoothly
- [ ] Board updates every 5 seconds (polling)
- [ ] Error messages are clear and helpful

## Edge Cases
- [ ] Handle network failures gracefully
- [ ] Prevent duplicate submissions
- [ ] Validate all form inputs
- [ ] Handle concurrent edits
- [ ] Session expiry redirects to login
