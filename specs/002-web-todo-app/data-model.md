# Data Model: Phase II Full-Stack Web Todo Application

**Feature**: Phase II Full-Stack Web Todo Application
**Date**: 2025-12-30
**Modeler**: Claude

## User Entity

### Structure
```python
class User(SQLModel, table=True):
    id: str = Field(default=None, primary_key=True)  # UUID from Better Auth
    email: str = Field(sa_column=Column(String, unique=True, index=True))
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)
```

### Fields and Constraints
- **id**:
  - Type: String (UUID from Better Auth)
  - Unique: Yes (primary key)
  - Required: Yes (automatically assigned by Better Auth)
  - Validation: Must be a valid UUID format

- **email**:
  - Type: String
  - Required: Yes
  - Validation: Must be a valid email format, unique across all users
  - Index: Yes (for efficient lookups)

- **created_at**:
  - Type: DateTime
  - Required: Yes (automatically set on creation)
  - Default: Current timestamp

- **updated_at**:
  - Type: DateTime
  - Required: Yes (automatically updated on changes)
  - Default: Current timestamp

## Todo Entity

### Structure
```python
class Todo(SQLModel, table=True):
    id: int = Field(default=None, primary_key=True)  # Auto-incrementing ID
    title: str = Field(sa_column=Column(String, nullable=False))
    description: Optional[str] = Field(default=None, sa_column=Column(Text))
    completed: bool = Field(default=False)
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)
    user_id: str = Field(foreign_key="user.id", ondelete="CASCADE")

    # Relationship
    user: Optional[User] = Relationship(back_populates="todos")
```

### Fields and Constraints
- **id**:
  - Type: Integer
  - Unique: Yes (primary key)
  - Required: Yes (auto-incrementing)
  - Validation: Positive integer only

- **title**:
  - Type: String
  - Required: Yes
  - Validation: Must contain at least one non-whitespace character
  - Max length: 255 characters

- **description**:
  - Type: String (optional)
  - Required: No (nullable)
  - Max length: Text field (unlimited)

- **completed**:
  - Type: Boolean
  - Required: Yes
  - Default: False
  - Values: True (complete) or False (incomplete)

- **created_at**:
  - Type: DateTime
  - Required: Yes (automatically set on creation)
  - Default: Current timestamp

- **updated_at**:
  - Type: DateTime
  - Required: Yes (automatically updated on changes)
  - Default: Current timestamp

- **user_id**:
  - Type: String (foreign key to User.id)
  - Required: Yes
  - Validation: Must reference an existing user
  - Cascade: Delete todos when user is deleted

### Relationships
- **User → Todos**: One-to-many (one user can have many todos)
- **Todo → User**: Many-to-one (each todo belongs to one user)

### Validation Rules
1. Todo titles must not be empty or contain only whitespace
2. Todos must be associated with a valid user
3. Users can only access their own todos
4. When a user is deleted, all their todos are automatically deleted (CASCADE)

### Database Operations
- Create: Insert new Todo record with associated user_id
- Read: Retrieve todos filtered by user_id
- Update: Modify Todo fields while maintaining user_id constraint
- Delete: Remove Todo record (or mark as deleted depending on requirements)

## Authentication Data Model
Better Auth handles authentication data externally, including:
- Session management
- Password hashing and verification
- Token generation and validation
- User registration and verification

The application will store the user ID from Better Auth in the User table to maintain the relationship between authenticated users and their todos.