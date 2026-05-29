# ResumeIQ - Production Deployment Guide

## 🚀 Deployment Overview

This guide covers deploying ResumeIQ to production using:
- **Frontend**: Vercel (Free tier available)
- **Backend**: Render (Free tier available)
- **Database**: MongoDB Atlas (Free tier available)

## 📋 Pre-Deployment Checklist

### Backend
- [ ] MongoDB Atlas cluster created
- [ ] Google Gemini API key obtained
- [ ] Strong SECRET_KEY generated
- [ ] Environment variables documented
- [ ] CORS origins configured
- [ ] Rate limiting configured
- [ ] Error handling tested
- [ ] API documentation reviewed

### Frontend
- [ ] Production build tested locally
- [ ] Environment variables configured
- [ ] API URL updated for production
- [ ] Error tracking setup (optional)
- [ ] Analytics configured (optional)
- [ ] SEO meta tags added
- [ ] Favicon and assets optimized

### Security
- [ ] Secrets not in code
- [ ] HTTPS enabled
- [ ] CORS properly configured
- [ ] Rate limiting enabled
- [ ] Input validation working
- [ ] Authentication tested
- [ ] Authorization tested

## 🗄️ MongoDB Atlas Setup (Database)

### Step 1: Create Account
```
1. Visit: https://www.mongodb.com/cloud/atlas
2. Click "Try Free"
3. Sign up with email or Google
4. Verify email address
```

### Step 2: Create Cluster
```
1. Click "Build a Database"
2. Choose "FREE" tier (M0 Sandbox)
3. Select cloud provider:
   - AWS (recommended)
   - Google Cloud
   - Azure
4. Choose region closest to your backend
5. Cluster Name: "ResumeIQ-Production"
6. Click "Create Cluster"
7. Wait 3-5 minutes for provisioning
```

### Step 3: Configure Database Access
```
1. Go to "Database Access" (left sidebar)
2. Click "Add New Database User"
3. Authentication Method: "Password"
4. Username: resumeiq_user
5. Password: Generate secure password (save it!)
6. Database User Privileges: "Read and write to any database"
7. Click "Add User"
```

### Step 4: Configure Network Access
```
1. Go to "Network Access" (left sidebar)
2. Click "Add IP Address"
3. For development:
   - Click "Allow Access from Anywhere"
   - IP Address: 0.0.0.0/0
4. For production (recommended):
   - Add Render's IP addresses
   - Or use "Allow Access from Anywhere" initially
5. Click "Confirm"
```

### Step 5: Get Connection String
```
1. Go to "Database" → "Connect"
2. Choose "Connect your application"
3. Driver: Python, Version: 3.12 or later
4. Copy connection string:
   mongodb+srv://resumeiq_user:<password>@cluster.mongodb.net/?retryWrites=true&w=majority
5. Replace <password> with your actual password
6. Save this for backend deployment
```

### Step 6: Create Database and Collections
```
The application will automatically create:
- Database: resumeiq
- Collections: users, resumes, reports
- Indexes: automatically created on startup
```

## 🤖 Google Gemini API Setup

### Step 1: Get API Key
```
1. Visit: https://makersuite.google.com/app/apikey
2. Sign in with Google account
3. Click "Create API Key"
4. Select existing project or create new
5. Copy the API key
6. Save securely (you won't see it again)
```

### Step 2: Test API Key (Optional)
```python
import google.generativeai as genai

genai.configure(api_key="YOUR_API_KEY")
model = genai.GenerativeModel('gemini-pro')
response = model.generate_content("Hello!")
print(response.text)
```

### Step 3: Set Usage Limits (Optional)
```
1. Go to Google Cloud Console
2. Navigate to APIs & Services
3. Find Generative Language API
4. Set quotas and limits as needed
```

## 🔧 Backend Deployment (Render)

### Step 1: Prepare Repository
```bash
# Ensure all files are committed
git add .
git commit -m "Prepare for deployment"
git push origin main
```

### Step 2: Create Render Account
```
1. Visit: https://render.com
2. Sign up with GitHub
3. Authorize Render to access repositories
```

### Step 3: Create Web Service
```
1. Click "New +" → "Web Service"
2. Connect your GitHub repository
3. Select "ResumeIQ" repository
4. Configure service:

   Name: resumeiq-backend
   Region: Choose closest to your users
   Branch: main
   Root Directory: backend
   Runtime: Python 3
   Build Command: pip install -r requirements.txt
   Start Command: uvicorn main:app --host 0.0.0.0 --port $PORT
   
5. Click "Advanced" for more options
```

### Step 4: Configure Environment Variables
```
Add these environment variables in Render dashboard:

Key: MONGODB_URL
Value: mongodb+srv://resumeiq_user:password@cluster.mongodb.net/?retryWrites=true&w=majority

Key: DATABASE_NAME
Value: resumeiq

Key: SECRET_KEY
Value: [Generate strong random key - see below]

Key: GEMINI_API_KEY
Value: [Your Gemini API key]

Key: ALLOWED_ORIGINS
Value: https://your-frontend-domain.vercel.app

Key: ALGORITHM
Value: HS256

Key: ACCESS_TOKEN_EXPIRE_MINUTES
Value: 30

Key: REFRESH_TOKEN_EXPIRE_DAYS
Value: 7

Key: MAX_FILE_SIZE
Value: 10485760

Key: DEBUG
Value: False
```

### Step 5: Generate SECRET_KEY
```python
# Run this Python code to generate a secure key
import secrets
print(secrets.token_urlsafe(32))
```

Or use command line:
```bash
python -c "import secrets; print(secrets.token_urlsafe(32))"
```

### Step 6: Deploy
```
1. Click "Create Web Service"
2. Wait for deployment (5-10 minutes)
3. Check logs for any errors
4. Note your backend URL: https://resumeiq-backend.onrender.com
```

### Step 7: Verify Deployment
```
1. Visit: https://resumeiq-backend.onrender.com
2. Should see: {"name":"ResumeIQ","version":"1.0.0","status":"running"}
3. Visit: https://resumeiq-backend.onrender.com/docs
4. Should see API documentation
```

### Step 8: Configure Custom Domain (Optional)
```
1. Go to service settings
2. Click "Custom Domain"
3. Add your domain
4. Update DNS records as instructed
```

## 🎨 Frontend Deployment (Vercel)

### Step 1: Prepare for Deployment
```bash
cd ResumeIQ-Frontend

# Update production environment
# Edit src/environments/environment.prod.ts
```

```typescript
export const environment = {
  production: true,
  apiUrl: 'https://resumeiq-backend.onrender.com'
};
```

```bash
# Test production build locally
npm run build

# Commit changes
git add .
git commit -m "Configure production environment"
git push origin main
```

### Step 2: Create Vercel Account
```
1. Visit: https://vercel.com
2. Sign up with GitHub
3. Authorize Vercel to access repositories
```

### Step 3: Import Project
```
1. Click "Add New..." → "Project"
2. Import "ResumeIQ" repository
3. Configure project:

   Framework Preset: Angular
   Root Directory: ResumeIQ-Frontend
   Build Command: npm run build
   Output Directory: dist/resume-iq-frontend/browser
   Install Command: npm install
   
4. Click "Deploy"
```

### Step 4: Configure Environment Variables
```
Add in Vercel dashboard (Settings → Environment Variables):

Key: NG_APP_API_URL
Value: https://resumeiq-backend.onrender.com

(Note: Angular doesn't use env vars at runtime, 
so you need to update environment.prod.ts instead)
```

### Step 5: Deploy
```
1. Vercel automatically deploys
2. Wait 2-5 minutes
3. Check deployment logs
4. Note your frontend URL: https://resumeiq.vercel.app
```

### Step 6: Update Backend CORS
```
1. Go back to Render dashboard
2. Update ALLOWED_ORIGINS environment variable:
   Value: https://resumeiq.vercel.app
3. Service will automatically redeploy
```

### Step 7: Configure Custom Domain (Optional)
```
1. Go to project settings in Vercel
2. Click "Domains"
3. Add your custom domain
4. Update DNS records:
   - Type: A
   - Name: @
   - Value: 76.76.21.21
   
   - Type: CNAME
   - Name: www
   - Value: cname.vercel-dns.com
```

### Step 8: Verify Deployment
```
1. Visit your Vercel URL
2. Test registration
3. Test login
4. Test resume upload
5. Test analysis
6. Check all features
```

## 🔄 Update Backend CORS (Important!)

After frontend deployment, update backend CORS:

```
1. Go to Render dashboard
2. Select your backend service
3. Go to Environment
4. Update ALLOWED_ORIGINS:
   https://resumeiq.vercel.app,https://www.yourdomain.com
5. Save changes (auto-redeploys)
```

## 🧪 Post-Deployment Testing

### Backend Health Check
```bash
# Check backend is running
curl https://resumeiq-backend.onrender.com/health

# Expected response:
{"status":"healthy"}
```

### API Documentation
```
Visit: https://resumeiq-backend.onrender.com/docs
Test endpoints directly from Swagger UI
```

### Frontend Testing
```
1. Visit your Vercel URL
2. Test user registration
3. Test user login
4. Upload a test resume
5. Run an analysis
6. Check dashboard
7. Test all navigation
8. Test on mobile device
9. Test in different browsers
```

### Integration Testing
```
1. Register new user
2. Upload resume (PDF)
3. Paste job description
4. Run analysis
5. Verify results display
6. Check dashboard updates
7. Test logout/login
8. Verify data persists
```

## 📊 Monitoring & Maintenance

### Render Monitoring
```
1. Dashboard shows:
   - CPU usage
   - Memory usage
   - Request count
   - Response times
   - Error rates

2. Set up alerts:
   - Go to service settings
   - Configure notifications
   - Add email/Slack webhooks
```

### Vercel Monitoring
```
1. Analytics tab shows:
   - Page views
   - Unique visitors
   - Performance metrics
   - Error tracking

2. Enable Web Analytics:
   - Go to project settings
   - Enable Analytics
   - View real-time data
```

### MongoDB Atlas Monitoring
```
1. Metrics tab shows:
   - Operations per second
   - Network traffic
   - Connections
   - Query performance

2. Set up alerts:
   - Go to Alerts
   - Configure thresholds
   - Add notification methods
```

## 🔐 Security Best Practices

### Production Checklist
- [ ] HTTPS enabled (automatic on Vercel/Render)
- [ ] Strong SECRET_KEY (32+ characters)
- [ ] MongoDB user has minimal permissions
- [ ] Network access restricted (if possible)
- [ ] Rate limiting enabled
- [ ] CORS properly configured
- [ ] Debug mode disabled (DEBUG=False)
- [ ] Error messages don't leak sensitive info
- [ ] File upload limits enforced
- [ ] Input validation on all endpoints

### Regular Maintenance
```
Weekly:
- Check error logs
- Monitor resource usage
- Review security alerts

Monthly:
- Update dependencies
- Review access logs
- Check for security updates
- Backup database

Quarterly:
- Security audit
- Performance optimization
- Cost review
- Feature planning
```

## 💰 Cost Estimation

### Free Tier Limits

**MongoDB Atlas (M0)**
- Storage: 512 MB
- RAM: Shared
- vCPU: Shared
- Connections: 500
- Cost: FREE

**Render (Free)**
- RAM: 512 MB
- CPU: Shared
- Bandwidth: 100 GB/month
- Sleeps after 15 min inactivity
- Cost: FREE

**Vercel (Hobby)**
- Bandwidth: 100 GB/month
- Builds: 6000 minutes/month
- Serverless executions: 100 GB-hours
- Cost: FREE

**Google Gemini API**
- Free tier: 60 requests/minute
- Cost: FREE (with limits)

### Paid Tier (If Needed)

**MongoDB Atlas (M10)**
- Storage: 10 GB
- RAM: 2 GB
- vCPU: 2
- Cost: ~$57/month

**Render (Starter)**
- RAM: 512 MB
- CPU: 0.5
- Always on
- Cost: $7/month

**Vercel (Pro)**
- Everything in Hobby
- More bandwidth
- Cost: $20/month

**Total Estimated**: $0-$84/month depending on usage

## 🚨 Troubleshooting

### Backend Issues

**Service won't start:**
```
1. Check Render logs
2. Verify all environment variables
3. Check MongoDB connection string
4. Verify Python version (3.12)
5. Check requirements.txt
```

**Database connection error:**
```
1. Verify MongoDB Atlas is running
2. Check connection string format
3. Verify IP whitelist
4. Check database user permissions
5. Test connection locally
```

**API returns 500 errors:**
```
1. Check Render logs
2. Verify Gemini API key
3. Check MongoDB connection
4. Review error messages
5. Test endpoints locally
```

### Frontend Issues

**Build fails:**
```
1. Check Vercel build logs
2. Verify Node version
3. Check package.json
4. Test build locally
5. Clear Vercel cache
```

**API calls fail:**
```
1. Check browser console
2. Verify API URL in environment.prod.ts
3. Check CORS configuration
4. Verify backend is running
5. Test API directly
```

**404 on refresh:**
```
1. Verify vercel.json configuration
2. Check routing setup
3. Ensure SPA fallback configured
```

## 📞 Support Resources

### Documentation
- Render: https://render.com/docs
- Vercel: https://vercel.com/docs
- MongoDB Atlas: https://docs.atlas.mongodb.com
- FastAPI: https://fastapi.tiangolo.com
- Angular: https://angular.io/docs

### Community
- Render Community: https://community.render.com
- Vercel Discussions: https://github.com/vercel/vercel/discussions
- MongoDB Forums: https://www.mongodb.com/community/forums
- Stack Overflow: Tag questions appropriately

## ✅ Deployment Complete!

Your ResumeIQ application is now live in production!

**URLs:**
- Frontend: https://resumeiq.vercel.app
- Backend: https://resumeiq-backend.onrender.com
- API Docs: https://resumeiq-backend.onrender.com/docs

**Next Steps:**
1. Share with users
2. Monitor performance
3. Collect feedback
4. Plan improvements
5. Scale as needed

---

**Deployment Guide Version**: 1.0.0  
**Last Updated**: 2024  
**Status**: Production Ready 🚀
