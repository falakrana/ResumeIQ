# ResumeIQ - Setup Commands

## Quick Start Guide

### Prerequisites Installation

```bash
# Check Node.js version (should be 22+)
node --version

# Check Python version (should be 3.12+)
python --version

# Check npm version
npm --version
```

## Backend Setup

### 1. Create Virtual Environment

```bash
# Navigate to backend directory
cd backend

# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate
```

### 2. Install Python Dependencies

```bash
# Install all required packages
pip install -r requirements.txt
```

### 3. Configure Environment Variables

```bash
# Copy example environment file
cp .env.example .env

# Edit .env file with your credentials
# Use your favorite text editor (notepad, vim, nano, etc.)
notepad .env  # Windows
# or
nano .env     # macOS/Linux
```

**Required Environment Variables:**
```env
MONGODB_URL=mongodb+srv://username:password@cluster.mongodb.net/?retryWrites=true&w=majority
DATABASE_NAME=resumeiq
SECRET_KEY=your-secret-key-here-change-in-production
GEMINI_API_KEY=your-gemini-api-key-here
ALLOWED_ORIGINS=http://localhost:4200
```

### 4. Run Backend Server

```bash
# Development mode with auto-reload
uvicorn main:app --reload --host 0.0.0.0 --port 8000

# Production mode
uvicorn main:app --host 0.0.0.0 --port 8000 --workers 4
```

Backend will be available at: **http://localhost:8000**
API Documentation: **http://localhost:8000/docs**

## Frontend Setup

### 1. Install Dependencies

```bash
# Navigate to frontend directory
cd ResumeIQ-Frontend

# Install all npm packages
npm install
```

### 2. Configure Environment

Edit `src/environments/environment.ts`:
```typescript
export const environment = {
  production: false,
  apiUrl: 'http://localhost:8000'
};
```

### 3. Run Frontend Server

```bash
# Development server
npm start

# Or explicitly
ng serve

# With specific port
ng serve --port 4200

# Open browser automatically
ng serve --open
```

Frontend will be available at: **http://localhost:4200**

### 4. Build for Production

```bash
# Production build
npm run build

# Build with specific configuration
ng build --configuration production

# Output will be in dist/resume-iq-frontend/browser/
```

## Docker Deployment

### Using Docker Compose (Recommended)

```bash
# Build and start all services
docker-compose up --build

# Run in detached mode
docker-compose up -d --build

# Stop all services
docker-compose down

# View logs
docker-compose logs -f

# Rebuild specific service
docker-compose up --build backend
docker-compose up --build frontend
```

### Individual Docker Commands

**Backend:**
```bash
cd backend

# Build image
docker build -t resumeiq-backend .

# Run container
docker run -p 8000:8000 --env-file .env resumeiq-backend

# Run with volume mounts
docker run -p 8000:8000 \
  --env-file .env \
  -v $(pwd)/uploads:/app/uploads \
  -v $(pwd)/reports:/app/reports \
  resumeiq-backend
```

**Frontend:**
```bash
cd ResumeIQ-Frontend

# Build image
docker build -t resumeiq-frontend .

# Run container
docker run -p 4200:80 resumeiq-frontend

# Run with custom port
docker run -p 8080:80 resumeiq-frontend
```

## MongoDB Atlas Setup

### 1. Create Account
```
Visit: https://www.mongodb.com/cloud/atlas
Sign up for free account
```

### 2. Create Cluster
```
1. Click "Build a Database"
2. Choose FREE tier (M0)
3. Select cloud provider and region
4. Click "Create Cluster"
```

### 3. Configure Database Access
```
1. Go to "Database Access"
2. Click "Add New Database User"
3. Choose "Password" authentication
4. Create username and password
5. Set role to "Read and write to any database"
6. Click "Add User"
```

### 4. Configure Network Access
```
1. Go to "Network Access"
2. Click "Add IP Address"
3. For development: Click "Allow Access from Anywhere" (0.0.0.0/0)
4. For production: Add specific IP addresses
5. Click "Confirm"
```

### 5. Get Connection String
```
1. Go to "Database" → "Connect"
2. Choose "Connect your application"
3. Copy the connection string
4. Replace <password> with your database user password
5. Add to .env file as MONGODB_URL
```

## Google Gemini API Setup

### 1. Get API Key
```
1. Visit: https://makersuite.google.com/app/apikey
2. Sign in with Google account
3. Click "Create API Key"
4. Copy the generated key
```

### 2. Add to Environment
```bash
# Add to backend/.env
GEMINI_API_KEY=your-api-key-here
```

## Vercel Deployment (Frontend)

### 1. Install Vercel CLI
```bash
npm install -g vercel
```

### 2. Login to Vercel
```bash
vercel login
```

### 3. Deploy
```bash
cd ResumeIQ-Frontend

# Deploy to preview
vercel

# Deploy to production
vercel --prod
```

### 4. Configure Environment Variables
```
1. Go to Vercel Dashboard
2. Select your project
3. Go to Settings → Environment Variables
4. Add: apiUrl = your-backend-url
```

## Render Deployment (Backend)

### 1. Create Account
```
Visit: https://render.com
Sign up with GitHub
```

### 2. Create Web Service
```
1. Click "New +" → "Web Service"
2. Connect your GitHub repository
3. Configure:
   - Name: resumeiq-backend
   - Environment: Python 3
   - Build Command: pip install -r requirements.txt
   - Start Command: uvicorn main:app --host 0.0.0.0 --port $PORT
```

### 3. Add Environment Variables
```
Add all variables from .env file:
- MONGODB_URL
- DATABASE_NAME
- SECRET_KEY
- GEMINI_API_KEY
- ALLOWED_ORIGINS (set to your Vercel URL)
```

### 4. Deploy
```
Click "Create Web Service"
Wait for deployment to complete
Copy the service URL
```

## Testing

### Backend Tests
```bash
cd backend

# Install test dependencies
pip install pytest pytest-asyncio httpx

# Run all tests
pytest

# Run with coverage
pytest --cov=app

# Run specific test file
pytest tests/test_auth.py
```

### Frontend Tests
```bash
cd ResumeIQ-Frontend

# Run unit tests
npm test

# Run tests with coverage
npm test -- --coverage

# Run e2e tests
npm run e2e
```

## Useful Development Commands

### Backend

```bash
# Format code with black
pip install black
black .

# Lint code with flake8
pip install flake8
flake8 .

# Type checking with mypy
pip install mypy
mypy .

# Generate requirements.txt
pip freeze > requirements.txt
```

### Frontend

```bash
# Lint code
ng lint

# Format code with Prettier
npm run format

# Check for updates
npm outdated

# Update dependencies
npm update

# Generate component
ng generate component features/my-component --standalone

# Generate service
ng generate service core/services/my-service

# Analyze bundle size
ng build --stats-json
npx webpack-bundle-analyzer dist/resume-iq-frontend/browser/stats.json
```

## Troubleshooting

### Backend Issues

**Port already in use:**
```bash
# Find process using port 8000
# Windows:
netstat -ano | findstr :8000
taskkill /PID <PID> /F

# macOS/Linux:
lsof -ti:8000 | xargs kill -9
```

**MongoDB connection error:**
```bash
# Check connection string format
# Ensure password is URL encoded
# Verify network access in MongoDB Atlas
# Check if IP is whitelisted
```

**Missing dependencies:**
```bash
# Reinstall all dependencies
pip install -r requirements.txt --force-reinstall
```

### Frontend Issues

**Node modules error:**
```bash
# Clear cache and reinstall
rm -rf node_modules package-lock.json
npm cache clean --force
npm install
```

**Port already in use:**
```bash
# Use different port
ng serve --port 4201
```

**Build errors:**
```bash
# Clear Angular cache
rm -rf .angular
ng build
```

## Production Checklist

### Backend
- [ ] Change SECRET_KEY to strong random value
- [ ] Set DEBUG=False
- [ ] Configure ALLOWED_ORIGINS with production URLs
- [ ] Set up MongoDB Atlas with IP whitelist
- [ ] Enable MongoDB Atlas backup
- [ ] Set up monitoring and logging
- [ ] Configure rate limiting
- [ ] Set up SSL/TLS certificates
- [ ] Review security headers

### Frontend
- [ ] Update environment.prod.ts with production API URL
- [ ] Enable production mode
- [ ] Optimize bundle size
- [ ] Configure CDN for static assets
- [ ] Set up error tracking (e.g., Sentry)
- [ ] Configure analytics
- [ ] Test on multiple browsers
- [ ] Test responsive design
- [ ] Optimize images and assets

### Database
- [ ] Set up automated backups
- [ ] Configure indexes for performance
- [ ] Set up monitoring and alerts
- [ ] Review security rules
- [ ] Plan for scaling

## Support

For issues or questions:
- Check documentation: README.md
- Review API docs: http://localhost:8000/docs
- Open GitHub issue
- Contact: support@resumeiq.com

---

**Happy Coding! 🚀**
