# API Contracts: Phase II Full-Stack Web Todo Application

**Feature**: Phase II Full-Stack Web Todo Application
**Date**: 2025-12-30
**Contract**: REST API Interface Specification

## Overview
This document specifies the RESTful API contracts for the todo application, defining endpoints, request/response formats, and authentication requirements.

## Authentication API Endpoints

### POST /api/auth/signup
**Purpose**: Register a new user account
**Authentication**: None required
**Request Body**:
```json
{
  "email": "user@example.com",
  "password": "securePassword123"
}
```
**Response**:
- 200: User created successfully with session token
- 400: Invalid input (email format, password strength)
- 409: Email already exists

### POST /api/auth/signin
**Purpose**: Authenticate existing user
**Authentication**: None required
**Request Body**:
```json
{
  "email": "user@example.com",
  "password": "securePassword123"
}
```
**Response**:
- 200: Authentication successful with session token
- 400: Invalid input
- 401: Invalid credentials

### POST /api/auth/signout
**Purpose**: End user session
**Authentication**: Bearer token required
**Response**:
- 200: Successfully signed out
- 401: Invalid or expired token

## Todo API Endpoints

### GET /api/todos
**Purpose**: Retrieve all todos for authenticated user
**Authentication**: Bearer token required
**Response**:
- 200: Array of todos
```json
[
  {
    "id": 1,
    "title": "Sample todo",
    "description": "Sample description",
    "completed": false,
    "created_at": "2025-12-30T10:00:00Z",
    "updated_at": "2025-12-30T10:00:00Z"
  }
]
```
- 401: Unauthorized (invalid token)
- 500: Server error

### POST /api/todos
**Purpose**: Create a new todo for authenticated user
**Authentication**: Bearer token required
**Request Body**:
```json
{
  "title": "New todo",
  "description": "Todo description (optional)",
  "completed": false
}
```
**Response**:
- 201: Todo created successfully
```json
{
  "id": 1,
  "title": "New todo",
  "description": "Todo description (optional)",
  "completed": false,
  "created_at": "2025-12-30T10:00:00Z",
  "updated_at": "2025-12-30T10:00:00Z"
}
```
- 400: Invalid input
- 401: Unauthorized (invalid token)
- 500: Server error

### GET /api/todos/{id}
**Purpose**: Retrieve a specific todo for authenticated user
**Authentication**: Bearer token required
**Response**:
- 200: Todo retrieved successfully
```json
{
  "id": 1,
  "title": "Sample todo",
  "description": "Sample description",
  "completed": false,
  "created_at": "2025-12-30T10:00:00Z",
  "updated_at": "2025-12-30T10:00:00Z"
}
```
- 401: Unauthorized (invalid token)
- 404: Todo not found
- 500: Server error

### PUT /api/todos/{id}
**Purpose**: Update a specific todo for authenticated user
**Authentication**: Bearer token required
**Request Body**:
```json
{
  "title": "Updated todo",
  "description": "Updated description (optional)",
  "completed": true
}
```
**Response**:
- 200: Todo updated successfully
```json
{
  "id": 1,
  "title": "Updated todo",
  "description": "Updated description (optional)",
  "completed": true,
  "created_at": "2025-12-30T10:00:00Z",
  "updated_at": "2025-12-30T11:00:00Z"
}
```
- 400: Invalid input
- 401: Unauthorized (invalid token)
- 404: Todo not found
- 500: Server error

### PATCH /api/todos/{id}/complete
**Purpose**: Toggle completion status of a specific todo
**Authentication**: Bearer token required
**Request Body**:
```json
{
  "completed": true
}
```
**Response**:
- 200: Todo completion status updated
```json
{
  "id": 1,
  "title": "Sample todo",
  "description": "Sample description",
  "completed": true,
  "created_at": "2025-12-30T10:00:00Z",
  "updated_at": "2025-12-30T11:00:00Z"
}
```
- 400: Invalid input
- 401: Unauthorized (invalid token)
- 404: Todo not found
- 500: Server error

### DELETE /api/todos/{id}
**Purpose**: Delete a specific todo for authenticated user
**Authentication**: Bearer token required
**Response**:
- 204: Todo deleted successfully
- 401: Unauthorized (invalid token)
- 404: Todo not found
- 500: Server error

## Error Response Format
All error responses follow this format:
```json
{
  "error": {
    "code": "ERROR_CODE",
    "message": "Human-readable error message",
    "details": "Optional additional details"
  }
}
```

## Authentication Flow
1. User signs up/signs in via frontend
2. Backend returns authentication token
3. Frontend stores token and includes in Authorization header for protected endpoints
4. Backend validates token for each protected request
5. Unauthorized requests return 401 status code