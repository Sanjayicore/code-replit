# 🏆 Fantasy Sports League - Dream11 Clone

A complete fantasy sports application built with Flask, featuring user authentication, team creation, contests, and live scoring - similar to Dream11!

## ✨ Features

- **User Authentication**: Secure registration and login with password hashing
- **Match Management**: Browse upcoming cricket matches
- **Fantasy Team Creation**: Build your dream team with 11 players within a 100 credits budget
- **Captain & Vice-Captain**: Select captain (2x points) and vice-captain (1.5x points)
- **Contest System**: Join contests with entry fees and compete for prize pools
- **Wallet Management**: Add funds and manage your balance
- **Live Leaderboard**: Track rankings and points in real-time
- **Responsive Design**: Beautiful gradient UI that works on all devices

## 🚀 Quick Start

### Demo Account
- **Username**: `player1`
- **Password**: `password`
- **Starting Balance**: ₹2000

### Running the Application

The application is already configured and running. Just access the webview to start playing!

## 📖 How to Play

### 1. Create Your Team
1. Browse upcoming matches
2. Click "Create Team" for any match
3. Select 11 players within 100 credits
4. Choose your captain and vice-captain
5. Filter by role: Batsman, Bowler, All-Rounder, Wicket-Keeper

### 2. Join Contests
1. View available contests for your match
2. Select entry fee level (Free, ₹50, ₹200)
3. Choose one of your created teams
4. Join and compete!

### 3. Track Performance
- Check the leaderboard for live rankings
- View your teams and their points
- Monitor your wallet balance

## 🛠️ Tech Stack

- **Backend**: Flask (Python)
- **Database**: SQLite with SQLAlchemy ORM
- **Frontend**: HTML, CSS, Vanilla JavaScript
- **Authentication**: Flask-Login with Werkzeug password hashing
- **Deployment**: Gunicorn WSGI server

## 📁 Project Structure

```
├── app.py                  # Main Flask application
├── backend/
│   ├── models.py          # Database models
│   ├── routes.py          # API endpoints
│   └── seed_data.py       # Sample data
├── frontend/
│   └── static/
│       ├── css/
│       │   └── style.css  # Responsive styles
│       └── js/
│           └── app.js     # Frontend logic
├── templates/             # HTML templates
│   ├── base.html
│   ├── index.html         # Login/Register
│   ├── dashboard.html     # User dashboard
│   ├── matches.html       # Match listing
│   ├── create_team.html   # Team builder
│   ├── contests.html      # Contest listing
│   ├── my_teams.html      # User teams
│   └── leaderboard.html   # Rankings
└── fantasy_sports.db      # SQLite database
```

## 🎮 Sample Data

The application comes pre-loaded with:
- 2 cricket matches (India vs Australia, England vs Pakistan)
- 22 real cricket players with accurate roles and credits
- 3 contest types:
  - Free Practice Contest
  - ₹50 Standard Contest (₹10,000 prize pool)
  - ₹200 Premium Contest (₹50,000 prize pool)

## 🔒 Security Features

- Password hashing using Werkzeug
- Session-based authentication with Flask-Login
- CORS enabled for secure API access
- Protected routes requiring authentication

## 🌐 API Endpoints

### Authentication
- `POST /api/auth/register` - Create account
- `POST /api/auth/login` - User login
- `POST /api/auth/logout` - Logout
- `GET /api/auth/user` - Get current user

### Matches & Players
- `GET /api/matches` - List all matches
- `GET /api/matches/<id>/players` - Get match players

### Teams
- `POST /api/teams/create` - Create fantasy team
- `GET /api/teams/my-teams` - Get user's teams

### Contests
- `GET /api/contests` - List contests
- `POST /api/contests/<id>/join` - Join contest
- `GET /api/contests/<id>/leaderboard` - View leaderboard

### Wallet
- `POST /api/wallet/add-funds` - Add money to wallet

## 🚀 Deployment

The app is configured for production deployment using Gunicorn. When you publish your Repl, it will automatically use the production-ready configuration.

## 🔮 Future Enhancements

- Payment gateway integration (Stripe/Razorpay)
- Real-time sports data API
- Push notifications
- Multiple sports support
- Social features and private contests
- Advanced player statistics
- Mobile app version

## 📝 License

This is a demo project built for educational purposes.

---

**Enjoy playing Fantasy Sports!** 🏏
