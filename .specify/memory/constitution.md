<!--
Sync Impact Report:
- Version change: 1.0.0 → 1.1.0 (technology matrix update)
- Modified principles: IV. Technology Constraints (updated to reflect phase-specific tech matrix)
- Added sections: Phase-specific technology matrix
- Removed sections: N/A
- Templates requiring updates:
  - .specify/templates/plan-template.md ✅ updated
  - .specify/templates/spec-template.md ✅ updated
  - .specify/templates/tasks-template.md ✅ updated
  - .specify/templates/commands/*.md ✅ updated
- Follow-up TODOs: None
-->
# Evolution of Todo Constitution

## Core Principles

### I. Spec-Driven Development (NON-NEGOTIABLE)
All development must follow the prescribed workflow: Constitution → Specs → Plan → Tasks → Implement. No agent may write code without approved specifications and tasks. This ensures alignment, traceability, and quality control across all phases of the project.

### II. Agent Behavior Rules
Agents must operate within defined constraints: no manual coding by humans, no feature invention beyond approved specifications, no deviation from approved specifications, and all refinement must occur at the specification level, not code level. This maintains consistency and prevents scope creep.

### III. Phase Governance
Each phase is strictly scoped by its specification with clear boundaries. Future-phase features must never leak into earlier phases to maintain proper evolutionary progression. Architecture may evolve only through updated specifications and plans, ensuring controlled evolution.

### IV. Technology Constraints
The project follows a defined technology stack that evolves by phase:
- **Phase I**: In-memory Python console application only (no databases, no web frameworks, no authentication)
- **Phase II**: Python REST API backend, Neon Serverless PostgreSQL, SQLModel ORM, Next.js frontend, Better Auth authentication, full-stack web application
- **Phase III+**: Advanced cloud infrastructure, agents, AI, orchestration frameworks
Deviations require constitutional amendment.

### V. Quality Principles
All code must follow clean architecture principles with stateless services where required, clear separation of concerns, and cloud-native readiness. This ensures maintainability, scalability, and proper system design across all components.

## Technology Standards

The Evolution of Todo project mandates specific technology choices to ensure consistency and compatibility across phases:

### Phase I (Console Application)
- Backend: Python console application only
- Database: None (in-memory storage only)
- Frontend: Console interface only
- Authentication: None
- Architecture: Single-file application with clean separation of concerns

### Phase II (Web Application)
- Backend: Python REST API (FastAPI framework)
- Database: Neon Serverless PostgreSQL with SQLModel ORM
- Frontend: Next.js (React, TypeScript)
- Authentication: Better Auth (signup/signin)
- Architecture: Full-stack web application
- Constraints: Authentication allowed starting Phase II, Web frontend allowed starting Phase II, Neon PostgreSQL allowed starting Phase II

### Phase III and Later
- Infrastructure: Docker, Kubernetes, Kafka, Dapr
- AI/Agents: OpenAI Agents SDK, MCP
- Advanced: Advanced cloud infrastructure, agents, AI, orchestration

## Development Workflow

All development must follow the mandatory workflow: Constitution → Specifications → Plan → Tasks → Implementation. This ensures proper design, planning, and execution discipline. No code may be written without approved specifications and corresponding tasks. All work must be traceable from constitutional principles through specifications to implementation.

## Governance

This constitution serves as the supreme governing document for all agents and phases of the Evolution of Todo project. All development activities must comply with these principles. Amendments require formal documentation, approval process, and migration planning. All pull requests and code reviews must verify constitutional compliance. This constitution supersedes all other practices and guidelines within the project.

**Version**: 1.1.0 | **Ratified**: 2025-12-29 | **Last Amended**: 2025-12-30