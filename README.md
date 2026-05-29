# ResumeIQ - AI-Powered Resume Analyzer

A comprehensive, production-ready SaaS application that helps job seekers optimize their resumes using AI-powered analysis. Get instant ATS scores, skill gap analysis, job match percentages, and actionable suggestions to land your dream job.

## 🚀 Features

- **ATS Score Analysis**: Get instant compatibility scores for Applicant Tracking Systems
- **Job Match Percentage**: See how well your resume matches job descriptions
- **Skill Gap Analysis**: Identify missing skills and get recommendations
- **AI-Powered Suggestions**: Receive intelligent, actionable improvement suggestions
- **Resume Rewriter**: Transform bullet points into professional statements
- **Interview Readiness Score**: Comprehensive scoring for interview likelihood
- **PDF Report Export**: Download detailed analysis reports
- **Dashboard Analytics**: Track your progress with comprehensive statistics
- **Dark/Light Mode**: Comfortable viewing in any environment
- **Responsive Design**: Works seamlessly on desktop, tablet, and mobile

## 🛠️ Tech Stack

### Frontend
- **Angular 21** - Modern web framework
- **TypeScript** - Type-safe development
- **Angular Material** - UI component library
- **Angular Signals** - Reactive state management
- **RxJS** - Reactive programming
- **Chart.js** - Data visualization
- **SCSS** - Advanced styling

### Backend
- **FastAPI** - High-performance Python web framework
- **Python 3.12** - Latest Python features
- **Pydantic** - Data validation
- **JWT Authentication** - Secure authentication
- **Google Gemini API** - AI-powered analysis
- **PyMuPDF** - PDF text extraction
- **MongoDB Atlas** - Cloud database

### Deployment
- **Frontend**: Vercel
- **Backend**: Render
- **Database**: MongoDB Atlas
- **Containerization**: Docker & Docker Compose

## 📋 Prerequisites

- Node.js 22+ and npm 10+
- Python 3.12+
- MongoDB Atlas account
- Google Gemini API key
- Docker (optional, for containerized deployment)

## 🔧 Installation

### Backend Setup

1. **Navigate to backend directory**:
```bash
cd backend
```

2. **Create virtual environment**:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. **Install dependencies**:
```bash
pip install -r requirements.txt
```

4. **Configure environment variables**:
```bash
cp .env.example .env
```

Edit `.env` with your configuration:
```env
MONGODB_URL=mongodb+srv://username:password@cluster.mongodb.net/?retryWrites=true&w=majority
DATABASE_NAME=resumeiq
SECRET_KEY=your-secret-key-here-change-in-production
GEMINI_API_KEY=your-gemini-api-key-here
ALLOWED_ORIGINS=http://localhost:4200
```

5. **Run the backend**:
```bash
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

Backend will be available at `http://localhost:8000`

### Frontend Setup

1. **Navigate to frontend directory**:
```bash
cd ResumeIQ-Frontend
```

2. **Install dependencies**:
```bash
npm install
```

3. **Configure environment**:
Edit `src/environments/environment.ts`:
```typescript
export const environment = {
  production: false,
  apiUrl: 'http://localhost:8000'
};
```

4. **Run the frontend**:
```bash
npm start
```

Frontend will be available at `http://localhost:4200`

## 🐳 Docker Deployment

### Using Docker Compose

1. **Create `.env` file** in the root directory with your configuration

2. **Build and run**:
```bash
docker-compose up --build
```

This will start:
- Backend on `http://localhost:8000`
- Frontend on `http://localhost:4200`

### Individual Docker Builds

**Backend**:
```bash
cd backend
docker build -t resumeiq-backend .
docker run -p 8000:8000 --env-file .env resumeiq-backend
```

**Frontend**:
```bash
cd ResumeIQ-Frontend
docker build -t resumeiq-frontend .
docker run -p 4200:80 resumeiq-frontend
```

## 📊 MongoDB Atlas Setup

1. **Create MongoDB Atlas account** at https://www.mongodb.com/cloud/atlas

2. **Create a new cluster**:
   - Choose free tier (M0)
   - Select your preferred region
   - Create cluster

3. **Configure database access**:
   - Database Access → Add New Database User
   - Create username and password
   - Grant read/write permissions

4. **Configure network access**:
   - Network Access → Add IP Address
   - Allow access from anywhere (0.0.0.0/0) for development
   - Restrict to specific IPs in production

5. **Get connection string**:
   - Clusters → Connect → Connect your application
   - Copy the connection string
   - Replace `<password>` with your database user password
   - Add to `.env` file as `MONGODB_URL`

## 🤖 Google Gemini API Setup

1. **Get API key**:
   - Visit https://makersuite.google.com/app/apikey
   - Create new API key
   - Copy the key

2. **Add to environment**:
```env
GEMINI_API_KEY=your-api-key-here
```

## 🚀 Deployment

### Frontend Deployment (Vercel)

1. **Install Vercel CLI**:
```bash
npm install -g vercel
```

2. **Deploy**:
```bash
cd ResumeIQ-Frontend
vercel --prod
```

3. **Configure environment variables** in Vercel dashboard:
   - `apiUrl`: Your backend URL

### Backend Deployment (Render)

1. **Create account** at https://render.com

2. **Create new Web Service**:
   - Connect your GitHub repository
   - Select backend directory
   - Build command: `pip install -r requirements.txt`
   - Start command: `uvicorn main:app --host 0.0.0.0 --port $PORT`

3. **Add environment variables** in Render dashboard:
   - All variables from `.env` file

4. **Deploy** and get your backend URL

## 📁 Project Structure

### Backend Structure
```
backend/
├── app/
│   ├── api/              # API route handlers
│   │   ├── auth.py
│   │   ├── resume.py
│   │   ├── analysis.py
│   │   ├── reports.py
│   │   └── profile.py
│   ├── auth/             # Authentication logic
│   │   ├── dependencies.py
│   │   ├── jwt_handler.py
│   │   └── password.py
│   ├── config/           # Configuration
│   │   └── settings.py
│   ├── database/         # Database connection
│   │   └── mongodb.py
│   ├── middleware/       # Custom middleware
│   │   ├── error_handler.py
│   │   └── rate_limiter.py
│   ├── models/           # Data models
│   │   ├── user.py
│   │   ├── resume.py
│   │   └── report.py
│   ├── schemas/          # Pydantic schemas
│   │   ├── auth.py
│   │   ├── analysis.py
│   │   └── profile.py
│   ├── services/         # Business logic
│   │   ├── analysis_service.py
│   │   ├── gemini_service.py
│   │   └── resume_parser.py
│   └── utils/            # Utility functions
├── uploads/              # Resume uploads
├── reports/              # Generated reports
├── main.py               # Application entry point
├── requirements.txt      # Python dependencies
└── Dockerfile
```

### Frontend Structure
```
ResumeIQ-Frontend/
├── src/
│   ├── app/
│   │   ├── core/                    # Core functionality
│   │   │   ├── guards/              # Route guards
│   │   │   ├── interceptors/        # HTTP interceptors
│   │   │   └── services/            # Core services
│   │   ├── features/                # Feature modules
│   │   │   ├── landing/             # Landing page
│   │   │   ├── auth/                # Authentication
│   │   │   │   ├── login/
│   │   │   │   └── register/
│   │   │   ├── dashboard/           # Dashboard
│   │   │   ├── upload/              # Resume upload
│   │   │   ├── analysis/            # Analysis results
│   │   │   ├── reports/             # Reports list
│   │   │   └── profile/             # User profile
│   │   ├── shared/                  # Shared components
│   │   │   ├── components/
│   │   │   ├── models/
│   │   │   └── services/
│   │   ├── app.config.ts
│   │   ├── app.routes.ts
│   │   └── app.ts
│   ├── environments/                # Environment configs
│   ├── styles.css                   # Global styles
│   └── index.html
├── angular.json
├── package.json
├── Dockerfile
└── nginx.conf
```

## 🔐 Security Features

- **JWT Authentication**: Secure token-based authentication
- **Password Hashing**: bcrypt for password security
- **Refresh Tokens**: Long-lived refresh tokens for better UX
- **Rate Limiting**: Prevent abuse with request rate limiting
- **Input Validation**: Comprehensive validation using Pydantic
- **CORS Configuration**: Controlled cross-origin requests
- **Secure File Upload**: File type and size validation
- **Environment Variables**: Sensitive data in environment variables

## 📝 API Documentation

Once the backend is running, visit:
- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

### Key Endpoints

#### Authentication
- `POST /auth/register` - Register new user
- `POST /auth/login` - Login user
- `POST /auth/refresh` - Refresh access token
- `POST /auth/logout` - Logout user
- `PUT /auth/change-password` - Change password

#### Resume
- `POST /resume/upload` - Upload resume PDF
- `GET /resume/history` - Get upload history
- `GET /resume/{id}` - Get specific resume
- `DELETE /resume/{id}` - Delete resume

#### Analysis
- `POST /analysis/run` - Run resume analysis
- `POST /analysis/rewrite` - Rewrite text with AI

#### Reports
- `GET /reports` - Get all reports (paginated)
- `GET /reports/{id}` - Get specific report
- `DELETE /reports/{id}` - Delete report
- `GET /reports/stats/dashboard` - Get dashboard statistics

#### Profile
- `GET /profile` - Get user profile
- `PUT /profile/update` - Update profile
- `DELETE /profile/delete` - Delete account
- `GET /profile/stats` - Get profile statistics

## 🧪 Testing

### Backend Tests
```bash
cd backend
pytest
```

### Frontend Tests
```bash
cd ResumeIQ-Frontend
npm test
```

## 🤝 Contributing

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License.

## 👥 Authors

- **Your Name** - Initial work

## 🙏 Acknowledgments

- Google Gemini API for AI-powered analysis
- MongoDB Atlas for database hosting
- Vercel and Render for deployment platforms
- Angular and FastAPI communities

## 📞 Support

For support, email support@resumeiq.com or open an issue in the repository.

## 🗺️ Roadmap

- [ ] Multi-language support
- [ ] Resume templates
- [ ] Cover letter analysis
- [ ] LinkedIn profile optimization
- [ ] Interview preparation tips
- [ ] Job board integration
- [ ] Team collaboration features
- [ ] Advanced analytics dashboard

---

Made with ❤️ by ResumeIQ Team
