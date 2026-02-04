# Research: Conversational Todo Management with MCP Tools

## Overview
This document consolidates research findings for implementing the AI-powered conversational Todo management system with MCP tools integration.

## Key Technologies Researched

### 1. OpenAI Agents SDK
- **Decision**: Use OpenAI Assistant API for the conversational agent
- **Rationale**: Best suited for maintaining conversation context and calling tools/functions based on user input
- **Alternatives considered**: LangChain, Anthropic Claude, custom NLP solutions
- **Resources**: OpenAI Assistant API documentation, sample implementations

### 2. Official MCP SDK
- **Decision**: Implement MCP server using the official Python SDK
- **Rationale**: Provides standardized way to expose tools for AI agents with proper schema validation
- **Alternatives considered**: Custom REST APIs, GraphQL, gRPC
- **Resources**: MCP specification, Python SDK documentation

### 3. FastAPI Framework
- **Decision**: Use FastAPI for the backend API
- **Rationale**: Excellent async support, automatic API documentation, Pydantic integration
- **Alternatives considered**: Flask, Django, Starlette
- **Resources**: FastAPI documentation, async programming best practices

### 4. Better Auth
- **Decision**: Implement authentication using Better Auth
- **Rationale**: Lightweight, easy integration with FastAPI, supports various auth methods
- **Alternatives considered**: Auth0, Firebase Auth, custom JWT implementation
- **Resources**: Better Auth documentation, FastAPI security guides

### 5. Neon PostgreSQL with SQLModel
- **Decision**: Use Neon Serverless PostgreSQL with SQLModel ORM
- **Rationale**: Serverless scaling, SQLModel provides Pydantic compatibility
- **Alternatives considered**: SQLite, MongoDB, Supabase
- **Resources**: SQLModel documentation, Neon PostgreSQL guides

### 6. ChatKit UI
- **Decision**: Integrate with existing ChatKit UI or similar React chat component
- **Rationale**: Provides ready-made chat interface that can display both messages and tool calls
- **Alternatives considered**: Custom chat UI, other chat libraries like react-chat-elements
- **Resources**: ChatKit documentation, React chat component examples

## Architecture Patterns

### 1. Statelessness Model
- **Decision**: Implement stateless APIs and MCP tools with database persistence
- **Rationale**: Aligns with constitutional constraint and enables horizontal scaling
- **Implementation**: Load conversation context from DB on each request

### 2. Conversation Continuity
- **Decision**: Store conversation history in database and hydrate context for each interaction
- **Rationale**: Enables natural conversation flow across multiple interactions
- **Implementation**: Conversation and Message entities with user association

### 3. MCP Tool Design
- **Decision**: Create specific MCP tools for each task operation (add_task, list_tasks, etc.)
- **Rationale**: Provides clean separation of concerns and auditability
- **Implementation**: Each tool follows the contract specified in the feature spec

## Implementation Approach

### Phase A: Foundation
- Set up FastAPI backend with Better Auth middleware
- Configure Neon PostgreSQL and SQLModel schemas
- Implement basic Task, Conversation, and Message models

### Phase B: MCP Server
- Initialize MCP server using Official MCP SDK
- Implement all task tools with strict schema validation
- Connect tools to database operations

### Phase C: AI Agent
- Define agent instructions aligned with Behavior Rules
- Register MCP tools with the agent
- Implement runner to handle tool invocation and responses

### Phase D: Chat API
- Implement /api/{user_id}/chat endpoint
- Persist conversations and messages
- Hydrate agent context from conversation history

### Phase E: Frontend Integration
- Connect ChatKit UI to chat endpoint
- Display assistant responses and tool calls
- Handle authentication flow

## Key Findings

1. OpenAI Assistant API supports function calling natively, making it ideal for MCP tool integration
2. SQLModel provides excellent integration between SQLAlchemy and Pydantic, simplifying data validation
3. Neon's serverless PostgreSQL offers cost-effective scaling for variable workloads
4. The stateless design requires careful consideration of session management and context loading
5. Error handling and graceful degradation are critical for user experience