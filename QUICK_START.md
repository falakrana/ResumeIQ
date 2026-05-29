# ResumeIQ - Quick Start Guide

## ⚡ 5-Minute Setup

### Prerequisites Check
```bash
node --version    # Should be 22+
python --version  # Should be 3.12+
npm --version     # Should be 10+
```

## 🚀 Backend Setup (2 minutes)

```bash
# 1. Navigate to backend
cd backend

# 2. Create virtual environment
python -m venv venv

# 3. Activate virtual environment
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate

# 4. Install dependencies
pip install -r requirements.txt

# 5. Setup environment
cp .env.example .env
# Edit .env with your MongoDB URL and Gemini API key

# 6. Run backend
uvicorn main:app --reload
```

✅ Backend running at: **http://localhost:8000**  
📚 API Docs at: **http://localhost:8000/docs**

## 🎨 Frontend Setup (2 minutes)

```bash
# 1. Navigate to frontend (in new terminal)
cd ResumeIQ-Frontend

# 2. Install dependencies
npm install

# 3. Run frontend
npm start
```

✅ Frontend running at: **http://localhost:4200**

## 🔑 Required API Keys

### MongoDB Atlas (Free)
1. Visit: https://www.mongodb.com/cloud/atlas
2. Create free cluster (M0)
3. Get connection string
4. Add to `backend/.env` as `MONGODB_URL`

### Google Gemini API (Free)
1. Visit: https://makersuite.google.com/app/apikey
2. Create API key
3. Add to `backend/.env` as `GEMINI_API_KEY`

## 📝 Environment Variables

Edit `backend/.env`:
```env
MONGODB_URL=mongodb+srv://user:pass@cluster.mongodb.net/
DATABASE_NAME=resumeiq
SECRET_KEY=your-secret-key-change-this
GEMINI_API_KEY=your-gemini-api-key
ALLOWED_ORIGINS=http://localhost:4200
```

## 🐳 Docker Quick Start (Alternative)

```bash
# 1. Create .env file in root directory

# 2. Run with Docker Compose
docker-compose up --build

# Frontend: http://localhost:4200
# Backend: http://localhost:8000
```

## 🧪 Test the Application

### 1. Register a New User
- Go to http://localhost:4200
- Click "Get Started" or "Register"
- Fill in your details
- Password must have: uppercase, lowercase, number, 8+ chars

### 2. Upload Resume
- Login to dashboard
- Click "New Analysis"
- Upload a PDF resume (max 10MB)
- Paste a job description
- Click "Analyze"

### 3. View Results
- See ATS score, match percentage, interview readiness
- Review matched and missing skills
- Read AI suggestions
- Download report (future feature)

## 📊 Project Structure

```
ResumeIQ/
├── backend/                 # FastAPI backend
│   ├── app/
│   │   ├── api/            # API routes
│   │   ├── services/       # Business logic
│   │   ├── models/         # Data models
│   │   └── config/         # Configuration
│   ├── main.py             # Entry point
│   └── requirements.txt    # Dependencies
│
├── ResumeIQ-Frontend/      # Angular frontend
│   ├── src/
│   │   ├── app/
│   │   │   ├── features/   # Feature modules
│   │   │   ├── core/       # Core services
│   │   │   └── shared/     # Shared components
│   │   └── environments/   # Environment configs
│   └── package.json        # Dependencies
│
├── docker-compose.yml      # Docker orchestration
├── README.md               # Main documentation
├── SETUP_COMMANDS.md       # Detailed commands
├── ARCHITECTURE.md         # System design
└── PROJECT_SUMMARY.md      # Project overview
```

## 🔧 Common Commands

### Backend
```bash
# Run development server
uvicorn main:app --reload

# Run on specific port
uvicorn main:app --reload --port 8080

# Run production
uvicorn main:app --host 0.0.0.0 --port 8000 --workers 4
```

### Frontend
```bash
# Development server
npm start

# Production build
npm run build

# Run tests
npm test

# Lint code
ng lint
```

### Docker
```bash
# Start all services
docker-compose up

# Start in background
docker-compose up -d

# Stop all services
docker-compose down

# View logs
docker-compose logs -f

# Rebuild
docker-compose up --build
```

## 🐛 Troubleshooting

### Backend Issues

**Port 8000 already in use:**
```bash
# Windows
netstat -ano | findstr :8000
taskkill /PID <PID> /F

# macOS/Linux
lsof -ti:8000 | xargs kill -9
```

**MongoDB connection error:**
- Check connection string format
- Verify IP is whitelisted in MongoDB Atlas
- Ensure password is URL-encoded

**Missing dependencies:**
```bash
pip install -r requirements.txt --force-reinstall
```

### Frontend Issues

**Port 4200 already in use:**
```bash
ng serve --port 4201
```

**Node modules error:**
```bash
rm -rf node_modules package-lock.json
npm cache clean --force
npm install
```

**Build errors:**
```bash
rm -rf .angular
ng build
```

## 📚 Documentation

- **Main README**: [README.md](README.md)
- **Setup Commands**: [SETUP_COMMANDS.md](SETUP_COMMANDS.md)
- **Architecture**: [ARCHITECTURE.md](ARCHITECTURE.md)
- **Project Summary**: [PROJECT_SUMMARY.md](PROJECT_SUMMARY.md)
- **API Docs**: http://localhost:8000/docs (when running)

## 🎯 Next Steps

1. ✅ Complete setup (you're here!)
2. 📖 Read [README.md](README.md) for detailed information
3. 🏗️ Review [ARCHITECTURE.md](ARCHITECTURE.md) for system design
4. 🚀 Deploy to production (see [SETUP_COMMANDS.md](SETUP_COMMANDS.md))
5. 🧪 Add tests
6. 📊 Monitor and optimize

## 💡 Tips

- Use **dark mode** for comfortable viewing (toggle in navbar)
- **Save your analyses** - they're stored in your dashboard
- **Try the demo** on landing page before registering
- **Check API docs** at /docs for backend endpoints
- **Use Docker** for consistent environment across machines

## 🆘 Need Help?

- Check documentation files
- Review error messages in browser console
- Check backend logs in terminal
- Verify environment variables
- Ensure all services are running

## 🎉 You're Ready!

Your ResumeIQ application is now running. Start by:
1. Creating an account
2. Uploading a resume
3. Analyzing against a job description
4. Reviewing your results

**Happy analyzing! 🚀**

---

**Quick Links:**
- Frontend: http://localhost:4200
- Backend: http://localhost:8000
- API Docs: http://localhost:8000/docs
- MongoDB Atlas: https://cloud.mongodb.com
- Gemini API: https://makersuite.google.com
