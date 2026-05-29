# ResumeIQ - System Architecture

## Overview

ResumeIQ is a modern, scalable SaaS application built with a microservices-inspired architecture, featuring a decoupled frontend and backend with cloud-native deployment.

## Architecture Diagram

```
┌─────────────────────────────────────────────────────────────────┐
│                         Client Layer                             │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐          │
│  │   Desktop    │  │    Tablet    │  │    Mobile    │          │
│  │   Browser    │  │   Browser    │  │   Browser    │          │
│  └──────────────┘  └──────────────┘  └──────────────┘          │
└────────────────────────────┬────────────────────────────────────┘
                             │ HTTPS
                             ▼
┌─────────────────────────────────────────────────────────────────┐
│                    Frontend (Angular 21)                         │
│                      Hosted on Vercel                            │
│  ┌──────────────────────────────────────────────────────────┐  │
│  │  Components: Landing, Auth, Dashboard, Upload, Analysis  │  │
│  │  Services: Auth, Resume, Analysis, Report, Profile       │  │
│  │  Guards: Auth Guard, Guest Guard                         │  │
│  │  Interceptors: Auth Interceptor                          │  │
│  │  State Management: Angular Signals                       │  │
│  └──────────────────────────────────────────────────────────┘  │
└────────────────────────────┬────────────────────────────────────┘
                             │ REST API (HTTPS)
                             ▼
┌─────────────────────────────────────────────────────────────────┐
│                    Backend (FastAPI)                             │
│                     Hosted on Render                             │
│  ┌──────────────────────────────────────────────────────────┐  │
│  │  API Layer                                                │  │
│  │  ├── /auth      - Authentication endpoints               │  │
│  │  ├── /resume    - Resume management                      │  │
│  │  ├── /analysis  - AI analysis                            │  │
│  │  ├── /reports   - Report management                      │  │
│  │  └── /profile   - User profile                           │  │
│  ├──────────────────────────────────────────────────────────┤  │
│  │  Middleware                                               │  │
│  │  ├── CORS Handler                                        │  │
│  │  ├── Rate Limiter                                        │  │
│  │  ├── Error Handler                                       │  │
│  │  └── JWT Validator                                       │  │
│  ├──────────────────────────────────────────────────────────┤  │
│  │  Services                                                 │  │
│  │  ├── Analysis Service  - Business logic                  │  │
│  │  ├── Gemini Service    - AI integration                  │  │
│  │  └── Resume Parser     - PDF processing                  │  │
│  └──────────────────────────────────────────────────────────┘  │
└────────────────┬───────────────────────┬────────────────────────┘
                 │                       │
                 ▼                       ▼
┌─────────────────────────┐  ┌──────────────────────────┐
│   MongoDB Atlas         │  │   Google Gemini API      │
│   (Database)            │  │   (AI Analysis)          │
│                         │  │                          │
│  Collections:           │  │  Features:               │
│  ├── users              │  │  ├── Resume Analysis     │
│  ├── resumes            │  │  ├── Text Rewriting      │
│  └── reports            │  │  └── Suggestions         │
└─────────────────────────┘  └──────────────────────────┘
```

## Technology Stack

### Frontend Stack

```
Angular 21
├── TypeScript 5.9
├── RxJS 7.8 (Reactive Programming)
├── Angular Signals (State Management)
├── Angular Material (UI Components)
├── Chart.js (Data Visualization)
├── SCSS (Styling)
└── Standalone Components (Modern Architecture)
```

### Backend Stack

```
FastAPI (Python 3.12)
├── Pydantic (Data Validation)
├── PyMongo (MongoDB Driver)
├── python-jose (JWT)
├── passlib (Password Hashing)
├── PyMuPDF (PDF Processing)
├── google-generativeai (Gemini API)
└── uvicorn (ASGI Server)
```

## Design Patterns

### Frontend Patterns

1. **Standalone Components**
   - Modern Angular architecture
   - Better tree-shaking
   - Improved lazy loading

2. **Signal-Based State Management**
   - Reactive state updates
   - Computed values
   - Effect-based side effects

3. **Service Layer Pattern**
   - Separation of concerns
   - Reusable business logic
   - Centralized API communication

4. **Guard Pattern**
   - Route protection
   - Authentication checks
   - Authorization logic

5. **Interceptor Pattern**
   - HTTP request/response manipulation
   - Token injection
   - Error handling

### Backend Patterns

1. **Clean Architecture**
   ```
   Presentation Layer (API Routes)
        ↓
   Business Logic Layer (Services)
        ↓
   Data Access Layer (Database)
   ```

2. **Repository Pattern**
   - Database abstraction
   - Testable data access
   - Flexible data sources

3. **Dependency Injection**
   - Loose coupling
   - Testability
   - Flexibility

4. **Middleware Pattern**
   - Cross-cutting concerns
   - Request/response processing
   - Error handling

5. **Service Layer Pattern**
   - Business logic encapsulation
   - Reusability
   - Testability

## Data Flow

### Authentication Flow

```
1. User submits credentials
   ↓
2. Frontend sends POST /auth/login
   ↓
3. Backend validates credentials
   ↓
4. Backend generates JWT tokens
   ↓
5. Frontend stores tokens
   ↓
6. Frontend includes token in subsequent requests
   ↓
7. Backend validates token via middleware
   ↓
8. Request proceeds to route handler
```

### Resume Analysis Flow

```
1. User uploads PDF
   ↓
2. Frontend sends multipart/form-data to /resume/upload
   ↓
3. Backend validates file (type, size)
   ↓
4. PyMuPDF extracts text from PDF
   ↓
5. Text stored in MongoDB
   ↓
6. User pastes job description
   ↓
7. Frontend sends POST /analysis/run
   ↓
8. Resume Parser extracts skills/keywords
   ↓
9. Gemini Service sends prompt to AI
   ↓
10. AI returns structured analysis
   ↓
11. Analysis Service calculates scores
   ↓
12. Report saved to MongoDB
   ↓
13. Results returned to frontend
   ↓
14. Frontend displays analysis with charts
```

## Security Architecture

### Authentication & Authorization

```
┌─────────────────────────────────────────────┐
│  JWT Token Structure                        │
├─────────────────────────────────────────────┤
│  Header:                                    │
│    - Algorithm: HS256                       │
│    - Type: JWT                              │
├─────────────────────────────────────────────┤
│  Payload:                                   │
│    - sub: user_id                           │
│    - exp: expiration_time                   │
│    - type: access/refresh                   │
├─────────────────────────────────────────────┤
│  Signature:                                 │
│    - HMACSHA256(header + payload + secret)  │
└─────────────────────────────────────────────┘
```

### Security Layers

1. **Transport Security**
   - HTTPS/TLS encryption
   - Secure headers
   - CORS configuration

2. **Authentication Security**
   - JWT tokens
   - Refresh token rotation
   - Password hashing (bcrypt)

3. **Authorization Security**
   - Route guards
   - API endpoint protection
   - User-specific data access

4. **Input Validation**
   - Pydantic schemas
   - File type validation
   - Size limits

5. **Rate Limiting**
   - Request throttling
   - DDoS protection
   - Abuse prevention

## Database Schema

### Users Collection

```javascript
{
  _id: ObjectId,
  name: String,
  email: String (unique, indexed),
  password: String (hashed),
  createdAt: DateTime (indexed)
}
```

### Resumes Collection

```javascript
{
  _id: ObjectId,
  userId: String (indexed),
  fileName: String,
  extractedText: String,
  uploadedAt: DateTime (indexed)
}

// Compound Index: (userId, uploadedAt)
```

### Reports Collection

```javascript
{
  _id: ObjectId,
  userId: String (indexed),
  resumeId: String,
  atsScore: Number (indexed),
  matchPercentage: Number,
  interviewReadinessScore: Number,
  missingSkills: Array<String>,
  matchedSkills: Array<String>,
  recommendedSkills: Array<String>,
  strengths: Array<String>,
  weaknesses: Array<String>,
  aiSuggestions: Array<String>,
  improvedSummary: String,
  jobDescription: String,
  resumeText: String,
  createdAt: DateTime (indexed)
}

// Compound Index: (userId, createdAt)
```

## API Architecture

### RESTful Design Principles

1. **Resource-Based URLs**
   ```
   /users/{id}
   /resumes/{id}
   /reports/{id}
   ```

2. **HTTP Methods**
   - GET: Retrieve resources
   - POST: Create resources
   - PUT: Update resources
   - DELETE: Remove resources

3. **Status Codes**
   - 200: Success
   - 201: Created
   - 400: Bad Request
   - 401: Unauthorized
   - 404: Not Found
   - 500: Server Error

4. **Response Format**
   ```json
   {
     "data": {},
     "message": "Success",
     "errors": []
   }
   ```

## Scalability Considerations

### Horizontal Scaling

```
Load Balancer
    ├── Backend Instance 1
    ├── Backend Instance 2
    ├── Backend Instance 3
    └── Backend Instance N
         ↓
    MongoDB Atlas (Auto-scaling)
```

### Caching Strategy

```
1. Browser Cache (Static Assets)
2. CDN Cache (Frontend)
3. Application Cache (Frequent Queries)
4. Database Indexes (Query Performance)
```

### Performance Optimizations

1. **Frontend**
   - Lazy loading routes
   - Code splitting
   - Tree shaking
   - Image optimization
   - Bundle size optimization

2. **Backend**
   - Database indexing
   - Query optimization
   - Connection pooling
   - Async operations
   - Response compression

3. **Database**
   - Compound indexes
   - Query optimization
   - Sharding (future)
   - Read replicas (future)

## Monitoring & Logging

### Application Monitoring

```
Frontend Monitoring
├── Error Tracking (Sentry)
├── Performance Metrics
├── User Analytics
└── Real User Monitoring

Backend Monitoring
├── API Response Times
├── Error Rates
├── Request Volumes
└── Resource Usage

Database Monitoring
├── Query Performance
├── Connection Pool
├── Storage Usage
└── Index Efficiency
```

### Logging Strategy

```
Log Levels:
├── ERROR: Application errors
├── WARNING: Potential issues
├── INFO: General information
└── DEBUG: Detailed debugging

Log Aggregation:
├── Application Logs
├── Access Logs
├── Error Logs
└── Audit Logs
```

## Deployment Architecture

### CI/CD Pipeline

```
Code Push (GitHub)
    ↓
Automated Tests
    ↓
Build Process
    ├── Frontend Build (Vercel)
    └── Backend Build (Render)
    ↓
Deployment
    ├── Frontend → Vercel CDN
    └── Backend → Render Containers
    ↓
Health Checks
    ↓
Production
```

### Environment Strategy

```
Development
├── Local MongoDB
├── Local Backend (localhost:8000)
└── Local Frontend (localhost:4200)

Staging
├── MongoDB Atlas (Staging Cluster)
├── Render (Staging Service)
└── Vercel (Preview Deployment)

Production
├── MongoDB Atlas (Production Cluster)
├── Render (Production Service)
└── Vercel (Production Deployment)
```

## Future Enhancements

### Planned Features

1. **Microservices Migration**
   - PDF Processing Service
   - AI Analysis Service
   - Notification Service
   - Report Generation Service

2. **Advanced Features**
   - Real-time collaboration
   - Resume templates
   - Cover letter analysis
   - Interview preparation

3. **Infrastructure**
   - Kubernetes orchestration
   - Service mesh
   - Message queue (RabbitMQ/Kafka)
   - Redis caching

4. **Analytics**
   - Advanced dashboards
   - Predictive analytics
   - A/B testing
   - User behavior tracking

---

**Architecture Version:** 1.0.0  
**Last Updated:** 2024  
**Maintained By:** ResumeIQ Team
