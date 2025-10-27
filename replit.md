# Fantasy Sports League - Dream11 Clone

## Project Overview
A complete fantasy sports application similar to Dream11, where users can create fantasy teams, join contests, and win prizes based on real player performances.

## Features Implemented

### Core Features
- ✅ User Authentication (Register, Login, Logout)
- ✅ Match Management with upcoming matches
- ✅ Player Database with roles and credits
- ✅ Fantasy Team Creation (11 players, captain, vice-captain)
- ✅ Contest System with entry fees and prize pools
- ✅ Wallet System for managing funds
- ✅ Leaderboard and Live Scoring
- ✅ Responsive UI with beautiful gradient design

### Technical Stack
- **Backend**: Flask (Python)
- **Database**: SQLite with SQLAlchemy ORM
- **Frontend**: HTML, CSS, JavaScript (Vanilla JS)
- **Authentication**: Flask-Login with password hashing
- **API**: RESTful JSON APIs

## Architecture

### Database Schema
1. **Users** - User accounts with wallet balance
2. **Matches** - Cricket matches (can be extended to other sports)
3. **Players** - Real players with roles and credit values
4. **UserTeams** - Fantasy teams created by users
5. **Contests** - Competitions with entry fees and prize pools
6. **ContestEntries** - User participation in contests

### Project Structure
```
├── app.py                 # Main Flask application
├── backend/
│   ├── models.py         # Database models
│   ├── routes.py         # API routes
│   └── seed_data.py      # Sample data seeding
├── frontend/
│   └── static/
│       ├── css/
│       │   └── style.css # Application styles
│       └── js/
│           └── app.js    # Frontend JavaScript
├── templates/            # HTML templates
│   ├── base.html
│   ├── index.html       # Login/Register
│   ├── dashboard.html   # User dashboard
│   ├── matches.html     # All matches
│   ├── create_team.html # Team builder
│   ├── contests.html    # Contest listing
│   ├── my_teams.html    # User's teams
│   └── leaderboard.html # Contest rankings
└── fantasy_sports.db    # SQLite database
```

## User Flows

### 1. Registration & Login
- Users can register with username, email, and password
- Demo account: username: `player1`, password: `password`
- Starting wallet balance: ₹2000

### 2. Creating a Fantasy Team
1. Browse upcoming matches
2. Click "Create Team" for a match
3. Select 11 players within 100 credits budget
4. Choose captain (2x points) and vice-captain (1.5x points)
5. Filter players by role (Batsman, Bowler, All-Rounder, Wicket-Keeper)
6. Save team with a custom name

### 3. Joining Contests
1. View available contests for a match
2. See entry fee, prize pool, and available spots
3. Select one of your teams
4. Join contest (entry fee deducted from wallet)

### 4. Viewing Results
- Check leaderboard to see rankings
- View your teams and their performance
- Track points in real-time

## Sample Data
The application comes pre-seeded with:
- 2 upcoming matches (India vs Australia, England vs Pakistan)
- 22 real cricket players with accurate roles and credits
- 3 different contest types (Free, Standard, Premium)
- 2 demo users (admin, player1)

## API Endpoints

### Authentication
- `POST /api/auth/register` - Create new account
- `POST /api/auth/login` - User login
- `POST /api/auth/logout` - User logout
- `GET /api/auth/user` - Get current user info

### Matches & Players
- `GET /api/matches` - List all matches
- `GET /api/matches/<id>/players` - Get players for a match

### Teams
- `POST /api/teams/create` - Create fantasy team
- `GET /api/teams/my-teams` - Get user's teams

### Contests
- `GET /api/contests` - List contests (optional match_id filter)
- `POST /api/contests/<id>/join` - Join a contest
- `GET /api/contests/<id>/leaderboard` - View rankings

### Wallet
- `POST /api/wallet/add-funds` - Add money to wallet

## Future Enhancements
- Payment gateway integration (Stripe/Razorpay)
- Real-time sports data API integration
- Push notifications for match updates
- Social features (invite friends, create private contests)
- Multiple sports support (Football, Basketball, etc.)
- Advanced statistics and player analysis
- Mobile app version
- Live match commentary
- Automated point calculation based on real match data

## Development
- Server runs on port 5000
- Debug mode enabled for development
- Auto-reloading on code changes
- SQLite database auto-created on first run

## Security Notes
- Passwords are hashed using Werkzeug's security functions
- Flask-Login manages user sessions
- CORS enabled for API access
- Production deployment should use proper WSGI server (Gunicorn)
- SECRET_KEY should be changed in production

## Recent Changes
- October 27, 2025: Complete fantasy sports application built from scratch
- Implemented all core features of Dream11
- Created beautiful responsive UI
- Added sample data for immediate testing

## User Preferences
- Modern, gradient-based UI design
- Responsive layout for all devices
- Intuitive user flows
- Real-time updates where applicable
