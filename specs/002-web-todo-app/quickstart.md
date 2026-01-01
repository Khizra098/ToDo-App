# Quickstart Guide: Phase II Full-Stack Web Todo Application

**Feature**: Phase II Full-Stack Web Todo Application
**Date**: 2025-12-30
**Version**: Phase II

## Getting Started

### Prerequisites
- Node.js 18+ for frontend
- Python 3.11+ for backend
- PostgreSQL (or Neon Serverless PostgreSQL account)
- Better Auth account/config

### Project Structure
The application consists of two main parts:
- `backend/` - FastAPI application with database integration
- `frontend/` - Next.js application with API communication

### Backend Setup

1. **Navigate to backend directory**
   ```bash
   cd backend
   ```

2. **Create virtual environment and install dependencies**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   pip install -r requirements.txt
   ```

3. **Set up environment variables**
   ```bash
   cp .env.example .env
   # Edit .env with your database and auth configuration
   ```

4. **Run database migrations**
   ```bash
   python -m alembic upgrade head
   ```

5. **Start the backend server**
   ```bash
   uvicorn src.main:app --reload --port 8000
   ```

### Frontend Setup

1. **Navigate to frontend directory**
   ```bash
   cd frontend
   ```

2. **Install dependencies**
   ```bash
   npm install
   ```

3. **Set up environment variables**
   ```bash
   cp .env.example .env.local
   # Edit .env.local with your backend API URL and auth configuration
   ```

4. **Start the development server**
   ```bash
   npm run dev
   ```

5. **Access the application**
   - Frontend: http://localhost:3000
   - Backend API: http://localhost:8000
   - Backend docs: http://localhost:8000/docs

### Development Workflow

#### Backend Development
- API endpoints are defined in `src/api/`
- Data models are in `src/models/`
- Business logic is in `src/services/`
- Run with `--reload` for hot-reloading during development

#### Frontend Development
- Pages are in `src/pages/`
- Components are in `src/components/`
- API calls are handled in `src/services/`
- Run with `npm run dev` for development server with hot-reloading

### Authentication Flow
1. Users sign up/sign in through the frontend
2. Authentication is handled by Better Auth
3. Auth tokens are stored in the browser
4. Protected API endpoints require valid tokens
5. Unauthorized access redirects to sign-in page

### Database Schema
- User table: stores user information from Better Auth
- Todo table: stores todos with foreign key to user
- Todos are automatically filtered by authenticated user

### API Testing
- Backend API documentation available at `/docs` endpoint
- Use the interactive API explorer to test endpoints
- All endpoints require proper authentication tokens

### Environment Configuration
- `NEXT_PUBLIC_API_URL`: Frontend variable pointing to backend API
- `DATABASE_URL`: Backend variable for Neon PostgreSQL connection
- Better Auth configuration variables for authentication