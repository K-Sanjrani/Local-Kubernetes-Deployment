<!--
Sync Impact Report:
Version change: 1.3.0 → 1.4.0
Modified principles:
- No material changes to principles, incrementing version for governance update
Added sections:
- None
Removed sections:
- None
Templates requiring updates:
- ✅ plan-template.md (constitution check section aligned)
- ✅ spec-template.md (requirements section aligned)
- ✅ tasks-template.md (task organization aligned)
- ⚠ sp.plan.toml (command workflow needs review for constitution alignment)
Follow-up TODOs: None
-->

# Project Constitution: AI-Powered Conversational Todo Management System

## Core Principles

### I. Objective
Deliver an AI-powered conversational Todo management system that allows authenticated users to manage tasks using natural language. The system must strictly follow an agentic workflow (spec → plan → tasks → implementation) and prohibit manual coding. All state must be persisted in Neon PostgreSQL, with stateless APIs and MCP tools.

### II. Non-Negotiable Constraints
- No manual coding; all implementation via Claude Code.
- All AI logic must use OpenAI Agents SDK.
- Task operations must be exposed exclusively via MCP tools using the Official MCP SDK.
- APIs and MCP tools must be stateless; persistence handled by the database.
- Authentication enforced via Better Auth.
- Full auditability: prompts, plans, and iterations must be reviewable.

### III. Success Criteria
- Users can add, list, update, complete, and delete tasks via natural language.
- Every user action maps to exactly one MCP tool invocation when applicable.
- Conversation state is persisted and recoverable.
- Tool calls are returned in the chat response for transparency.

### IV. Technology Constraints
The project follows strict technology constraints to maintain controlled evolution:
- Backend: Python with FastAPI
- Database: Neon Serverless PostgreSQL with SQLModel ORM
- Authentication: Better Auth
- AI Logic: OpenAI Agents SDK
- MCP Tools: Official MCP SDK for task operations
- APIs and MCP Tools: Must be stateless; persistence handled by the database
- Frontend: Next.js (React, TypeScript) for web interface
This ensures proper technology adoption and controlled evolution across the project lifecycle.

### V. Quality Principles
All code and architecture must follow quality principles: Clean architecture patterns, Stateless services where required, Clear separation of concerns, Cloud-native readiness, and Full auditability of prompts, plans, and iterations. These principles ensure maintainability, scalability, and robustness of the solution.

### VI. Implementation Stability
The constitution remains stable across all phases and acts as the supreme governing document for all agents. Changes to the constitution require formal amendment procedures and must be justified by significant architectural or organizational shifts.

## Development Workflow

All development follows the Spec-Driven Development workflow:
1. Constitution defines governing principles
2. Specifications detail features and requirements
3. Architectural plans outline implementation approach
4. Task lists break down implementation steps
5. Implementation follows approved tasks only
6. All changes must pass compliance verification against constitution

## Governance

This constitution supersedes all other development practices and guidelines. All agents must comply with these principles. Amendments require formal documentation, approval process, and migration planning. All PRs and reviews must verify constitution compliance. All complexity must be justified against these principles. Use this constitution for runtime development guidance.

**Version**: 1.4.0 | **Ratified**: 2026-01-02 | **Last Amended**: 2026-02-02