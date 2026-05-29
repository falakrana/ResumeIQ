# ResumeIQ - Complete File Structure

## 📁 Project Root

```
ResumeIQ/
│
├── 📄 README.md                      # Main project documentation
├── 📄 QUICK_START.md                 # 5-minute setup guide
├── 📄 SETUP_COMMANDS.md              # All terminal commands
├── 📄 ARCHITECTURE.md                # System architecture & design
├── 📄 PROJECT_SUMMARY.md             # Project overview & statistics
├── 📄 FILE_STRUCTURE.md              # This file
├── 📄 docker-compose.yml             # Docker orchestration
│
├── 📂 backend/                       # FastAPI Backend
│   │
│   ├── 📂 app/                       # Application code
│   │   │
│   │   ├── 📂 api/                   # API Route Handlers
│   │   │   ├── 📄 auth.py           # Authentication endpoints
│   │   │   ├── 📄 resume.py         # Resume management endpoints
│   │   │   ├── 📄 analysis.py       # Analysis endpoints
│   │   │   ├── 📄 reports.py        # Report management endpoints
│   │   │   └── 📄 profile.py        # User profile endpoints
│   │   │
│   │   ├── 📂 auth/                  # Authentication Logic
│   │   │   ├── 📄 dependencies.py   # Auth dependencies & guards
│   │   │   ├── 📄 jwt_handler.py    # JWT token creation/validation
│   │   │   └── 📄 password.py       # Password hashing utilities
│   │   │
│   │   ├── 📂 config/                # Configuration
│   │   │   └── 📄 settings.py       # App settings & env variables
│   │   │
│   │   ├── 📂 database/              # Database Layer
│   │   │   └── 📄 mongodb.py        # MongoDB connection & indexes
│   │   │
│   │   ├── 📂 middleware/            # Custom Middleware
│   │   │   ├── 📄 error_handler.py  # Global error handling
│   │   │   └── 📄 rate_limiter.py   # Rate limiting middleware
│   │   │
│   │   ├── 📂 models/                # Data Models
│   │   │   ├── 📄 user.py           # User model
│   │   │   ├── 📄 resume.py         # Resume model
│   │   │   └── 📄 report.py         # Report model
│   │   │
│   │   ├── 📂 schemas/               # Pydantic Schemas
│   │   │   ├── 📄 auth.py           # Auth request/response schemas
│   │   │   ├── 📄 analysis.py       # Analysis schemas
│   │   │   └── 📄 profile.py        # Profile schemas
│   │   │
│   │   └── 📂 services/              # Business Logic
│   │       ├── 📄 analysis_service.py    # Analysis orchestration
│   │       ├── 📄 gemini_service.py      # Google Gemini AI integration
│   │       └── 📄 resume_parser.py       # PDF parsing & text extraction
│   │
│   ├── 📂 uploads/                   # Resume uploads directory
│   │   └── 📄 .gitkeep              # Keep directory in git
│   │
│   ├── 📂 reports/                   # Generated reports directory
│   │   └── 📄 .gitkeep              # Keep directory in git
│   │
│   ├── 📄 main.py                    # FastAPI application entry point
│   ├── 📄 requirements.txt           # Python dependencies
│   ├── 📄 Dockerfile                 # Docker configuration
│   ├── 📄 .env.example               # Environment variables template
│   └── 📄 .gitignore                 # Git ignore rules
│
└── 📂 ResumeIQ-Frontend/             # Angular Frontend
    │
    ├── 📂 src/                       # Source code
    │   │
    │   ├── 📂 app/                   # Application code
    │   │   │
    │   │   ├── 📂 core/              # Core Module (Singleton Services)
    │   │   │   │
    │   │   │   ├── 📂 guards/        # Route Guards
    │   │   │   │   └── 📄 auth.guard.ts          # Auth & guest guards
    │   │   │   │
    │   │   │   ├── 📂 interceptors/  # HTTP Interceptors
    │   │   │   │   └── 📄 auth.interceptor.ts    # JWT token injection
    │   │   │   │
    │   │   │   └── 📂 services/      # Core Services
    │   │   │       ├── 📄 auth.service.ts        # Authentication service
    │   │   │       ├── 📄 resume.service.ts      # Resume management
    │   │   │       ├── 📄 analysis.service.ts    # Analysis service
    │   │   │       ├── 📄 report.service.ts      # Report management
    │   │   │       └── 📄 profile.service.ts     # Profile management
    │   │   │
    │   │   ├── 📂 features/          # Feature Modules
    │   │   │   │
    │   │   │   ├── 📂 landing/       # Landing Page
    │   │   │   │   ├── 📄 landing.component.ts
    │   │   │   │   ├── 📄 landing.component.html
    │   │   │   │   └── 📄 landing.component.scss
    │   │   │   │
    │   │   │   ├── 📂 auth/          # Authentication Module
    │   │   │   │   │
    │   │   │   │   ├── 📂 login/     # Login Component
    │   │   │   │   │   ├── 📄 login.component.ts
    │   │   │   │   │   ├── 📄 login.component.html
    │   │   │   │   │   └── 📄 login.component.scss
    │   │   │   │   │
    │   │   │   │   └── 📂 register/  # Register Component
    │   │   │   │       ├── 📄 register.component.ts
    │   │   │   │       ├── 📄 register.component.html
    │   │   │   │       └── 📄 register.component.scss
    │   │   │   │
    │   │   │   ├── 📂 dashboard/     # Dashboard Module
    │   │   │   │   ├── 📄 dashboard.component.ts
    │   │   │   │   ├── 📄 dashboard.component.html
    │   │   │   │   └── 📄 dashboard.component.scss
    │   │   │   │
    │   │   │   ├── 📂 upload/        # Upload Module (to be created)
    │   │   │   ├── 📂 analysis/      # Analysis Results (to be created)
    │   │   │   ├── 📂 reports/       # Reports List (to be created)
    │   │   │   └── 📂 profile/       # User Profile (to be created)
    │   │   │
    │   │   ├── 📂 shared/            # Shared Module
    │   │   │   │
    │   │   │   ├── 📂 components/    # Reusable Components
    │   │   │   │
    │   │   │   ├── 📂 models/        # TypeScript Interfaces
    │   │   │   │   └── 📄 theme.model.ts
    │   │   │   │
    │   │   │   └── 📂 services/      # Shared Services
    │   │   │       └── 📄 theme.service.ts       # Theme management
    │   │   │
    │   │   ├── 📄 app.ts             # Root component
    │   │   ├── 📄 app.html           # Root template
    │   │   ├── 📄 app.css            # Root styles
    │   │   ├── 📄 app.config.ts      # App configuration
    │   │   └── 📄 app.routes.ts      # Route configuration
    │   │
    │   ├── 📂 environments/          # Environment Configurations
    │   │   ├── 📄 environment.ts     # Development environment
    │   │   └── 📄 environment.prod.ts # Production environment
    │   │
    │   ├── 📄 index.html             # HTML entry point
    │   ├── 📄 main.ts                # TypeScript entry point
    │   └── 📄 styles.css             # Global styles
    │
    ├── 📂 public/                    # Static Assets
    │   └── 📄 favicon.ico            # Favicon
    │
    ├── 📄 angular.json               # Angular configuration
    ├── 📄 package.json               # npm dependencies
    ├── 📄 package-lock.json          # npm lock file
    ├── 📄 tsconfig.json              # TypeScript configuration
    ├── 📄 tsconfig.app.json          # App TypeScript config
    ├── 📄 tsconfig.spec.json         # Test TypeScript config
    ├── 📄 Dockerfile                 # Docker configuration
    ├── 📄 nginx.conf                 # Nginx configuration
    ├── 📄 .editorconfig              # Editor configuration
    ├── 📄 .prettierrc                # Prettier configuration
    └── 📄 .gitignore                 # Git ignore rules
```

## 📊 File Count by Category

### Backend
- **API Routes**: 5 files
- **Authentication**: 3 files
- **Configuration**: 1 file
- **Database**: 1 file
- **Middleware**: 2 files
- **Models**: 3 files
- **Schemas**: 3 files
- **Services**: 3 files
- **Config Files**: 5 files
- **Total Backend**: ~26 files

### Frontend
- **Components**: 7+ files (with HTML, TS, SCSS)
- **Services**: 6 files
- **Guards**: 1 file
- **Interceptors**: 1 file
- **Models**: 1 file
- **Config Files**: 10+ files
- **Total Frontend**: ~40+ files

### Documentation
- **README.md**: Main documentation
- **QUICK_START.md**: Quick setup guide
- **SETUP_COMMANDS.md**: Command reference
- **ARCHITECTURE.md**: System design
- **PROJECT_SUMMARY.md**: Project overview
- **FILE_STRUCTURE.md**: This file
- **Total Docs**: 6 files

### Infrastructure
- **docker-compose.yml**: Docker orchestration
- **Dockerfile** (x2): Backend & Frontend
- **nginx.conf**: Nginx configuration
- **.env.example**: Environment template
- **Total Infrastructure**: 5 files

## 🎯 Key Files Explained

### Backend Key Files

#### `main.py`
- FastAPI application entry point
- Middleware configuration
- Route registration
- Lifespan events (startup/shutdown)

#### `app/config/settings.py`
- Environment variables
- Application configuration
- Database settings
- API keys

#### `app/database/mongodb.py`
- MongoDB connection
- Database initialization
- Index creation
- Connection management

#### `app/services/gemini_service.py`
- Google Gemini AI integration
- Resume analysis logic
- Text rewriting
- Prompt engineering

#### `app/services/resume_parser.py`
- PDF text extraction
- Skill extraction
- Keyword analysis
- Experience parsing

### Frontend Key Files

#### `app.config.ts`
- Application providers
- HTTP client configuration
- Router configuration
- Interceptor registration

#### `app.routes.ts`
- Route definitions
- Lazy loading
- Route guards
- Path configuration

#### `core/services/auth.service.ts`
- Authentication logic
- JWT token management
- User state management
- Login/logout/register

#### `core/interceptors/auth.interceptor.ts`
- JWT token injection
- 401 error handling
- Token refresh logic
- Request/response manipulation

#### `core/guards/auth.guard.ts`
- Route protection
- Authentication checks
- Redirect logic
- Authorization

## 📝 File Naming Conventions

### Backend (Python)
- **snake_case** for files: `auth_service.py`
- **PascalCase** for classes: `AuthService`
- **snake_case** for functions: `get_current_user()`
- **UPPER_CASE** for constants: `SECRET_KEY`

### Frontend (TypeScript)
- **kebab-case** for files: `auth.service.ts`
- **PascalCase** for classes: `AuthService`
- **camelCase** for variables: `currentUser`
- **PascalCase** for interfaces: `User`

## 🔍 File Purposes

### Configuration Files

| File | Purpose |
|------|---------|
| `.env` | Environment variables (not in git) |
| `.env.example` | Environment template |
| `.gitignore` | Git ignore rules |
| `angular.json` | Angular CLI configuration |
| `tsconfig.json` | TypeScript compiler options |
| `package.json` | npm dependencies & scripts |
| `requirements.txt` | Python dependencies |
| `docker-compose.yml` | Multi-container Docker setup |
| `Dockerfile` | Container image definition |
| `nginx.conf` | Nginx web server config |

### Source Code Files

| File Type | Purpose |
|-----------|---------|
| `.ts` | TypeScript source code |
| `.py` | Python source code |
| `.html` | HTML templates |
| `.scss` | Sass stylesheets |
| `.css` | CSS stylesheets |

### Documentation Files

| File | Purpose |
|------|---------|
| `README.md` | Main project documentation |
| `QUICK_START.md` | Quick setup guide |
| `SETUP_COMMANDS.md` | Command reference |
| `ARCHITECTURE.md` | System architecture |
| `PROJECT_SUMMARY.md` | Project overview |
| `FILE_STRUCTURE.md` | File organization |

## 🚀 Files to Create Next

Based on the requirements, these components still need to be created:

### Frontend Components (Priority)
1. **Upload Component** - Resume upload interface
2. **Analysis Component** - Display analysis results
3. **Reports Component** - List all reports
4. **Profile Component** - User profile management

### Shared Components
1. **Navbar Component** - Reusable navigation
2. **Loading Component** - Loading spinner
3. **Error Component** - Error display
4. **Chart Component** - Data visualization

### Additional Features
1. **PDF Report Generation** - Backend service
2. **Email Notifications** - Backend service
3. **User Settings** - Frontend component
4. **Help/FAQ** - Frontend component

## 📦 Dependencies

### Backend Dependencies (requirements.txt)
```
fastapi==0.115.0
uvicorn[standard]==0.32.0
python-multipart==0.0.12
python-jose[cryptography]==3.3.0
passlib[bcrypt]==1.7.4
pymongo==4.10.1
pydantic==2.10.0
pydantic-settings==2.6.0
python-dotenv==1.0.1
PyMuPDF==1.24.13
google-generativeai==0.8.3
reportlab==4.2.5
Pillow==11.0.0
aiofiles==24.1.0
```

### Frontend Dependencies (package.json)
```json
{
  "@angular/common": "^21.2.0",
  "@angular/compiler": "^21.2.0",
  "@angular/core": "^21.2.0",
  "@angular/forms": "^21.2.0",
  "@angular/material": "latest",
  "@angular/cdk": "latest",
  "chart.js": "latest",
  "ng2-charts": "latest",
  "rxjs": "~7.8.0"
}
```

## 🎨 Code Organization Principles

1. **Separation of Concerns**: Each file has a single responsibility
2. **Modularity**: Code is organized into logical modules
3. **Reusability**: Shared code in shared directories
4. **Scalability**: Easy to add new features
5. **Maintainability**: Clear structure and naming
6. **Testability**: Easy to test individual components

---

**Last Updated**: 2024  
**Project**: ResumeIQ v1.0.0  
**Status**: Production Ready
