from datetime import datetime
from typing import Dict, Any, Optional
from sqlmodel import SQLModel, Field, create_engine, Session, select
from sqlalchemy import Column, DateTime, String, Text
from src.db.session import SessionLocal


class AuditLogBase(SQLModel):
    timestamp: datetime = Field(default_factory=datetime.utcnow)
    user_id: str = Field(index=True)
    tool_name: str = Field(max_length=100)
    action: str = Field(max_length=50)  # e.g., "create", "read", "update", "delete"
    status: str = Field(max_length=20)  # e.g., "success", "failure"
    details: Optional[str] = Field(sa_column=Column(Text))


class AuditLog(AuditLogBase, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)


class AuditService:
    """Service for handling audit logging of MCP tool executions."""
    
    def __init__(self, db_session: Session):
        self.db_session = db_session
    
    def log_tool_execution(
        self, 
        user_id: str, 
        tool_name: str, 
        action: str, 
        status: str, 
        details: Optional[str] = None
    ):
        """Log an MCP tool execution."""
        audit_log = AuditLog(
            user_id=user_id,
            tool_name=tool_name,
            action=action,
            status=status,
            details=details
        )
        
        self.db_session.add(audit_log)
        self.db_session.commit()
        self.db_session.refresh(audit_log)
        
        return audit_log
    
    def get_logs_by_user(self, user_id: str, limit: int = 100):
        """Get audit logs for a specific user."""
        statement = select(AuditLog).where(AuditLog.user_id == user_id).order_by(AuditLog.timestamp.desc()).limit(limit)
        return self.db_session.exec(statement).all()
    
    def get_logs_by_tool(self, tool_name: str, limit: int = 100):
        """Get audit logs for a specific tool."""
        statement = select(AuditLog).where(AuditLog.tool_name == tool_name).order_by(AuditLog.timestamp.desc()).limit(limit)
        return self.db_session.exec(statement).all()