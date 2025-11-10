"""
Security Logger Module

Provides comprehensive logging and audit capabilities for the security agent.
Includes security-specific logging features and audit trail functionality.
"""

import logging
import logging.handlers
import json
import os
from datetime import datetime
from typing import Dict, Any, Optional
from pathlib import Path
import threading
from dataclasses import dataclass, asdict


@dataclass
class AuditEvent:
    """Audit event structure for security logging"""
    timestamp: str
    event_type: str
    user: str
    action: str
    target: Optional[str] = None
    result: str = "success"
    details: Optional[Dict[str, Any]] = None


class SecurityLogger:
    """
    Enhanced security logger with audit capabilities and structured logging
    """
    
    def __init__(self, log_level: str = "INFO", log_file: str = None, 
                 audit_log: bool = True, max_bytes: int = 10*1024*1024, 
                 backup_count: int = 5):
        """
        Initialize security logger
        
        Args:
            log_level: Logging level (DEBUG, INFO, WARNING, ERROR, CRITICAL)
            log_file: Main log file path
            audit_log: Whether to enable audit logging
            max_bytes: Maximum size for rotating log files
            backup_count: Number of backup log files to keep
        """
        self.log_level = getattr(logging, log_level.upper())
        self.audit_enabled = audit_log
        self.lock = threading.Lock()
        
        # Configure main logger
        self.logger = logging.getLogger("SecurityAgent")
        self.logger.setLevel(self.log_level)
        
        # Clear existing handlers
        self.logger.handlers.clear()
        
        # Console handler
        console_handler = logging.StreamHandler()
        console_formatter = logging.Formatter(
            '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
        )
        console_handler.setFormatter(console_formatter)
        self.logger.addHandler(console_handler)
        
        # File handler with rotation
        if log_file:
            # Ensure log directory exists
            log_path = Path(log_file)
            log_path.parent.mkdir(parents=True, exist_ok=True)
            
            file_handler = logging.handlers.RotatingFileHandler(
                log_file, maxBytes=max_bytes, backupCount=backup_count
            )
            file_formatter = logging.Formatter(
                '%(asctime)s - %(name)s - %(levelname)s - %(funcName)s:%(lineno)d - %(message)s'
            )
            file_handler.setFormatter(file_formatter)
            self.logger.addHandler(file_handler)
        
        # Audit logger
        self.audit_logger = None
        if self.audit_enabled:
            self.audit_logger = logging.getLogger("SecurityAgent.Audit")
            self.audit_logger.setLevel(logging.INFO)
            
            audit_file = log_file.replace('.log', '_audit.log') if log_file else 'security_audit.log'
            audit_handler = logging.handlers.RotatingFileHandler(
                audit_file, maxBytes=max_bytes, backupCount=backup_count
            )
            audit_formatter = logging.Formatter(
                '%(asctime)s - AUDIT - %(message)s'
            )
            audit_handler.setFormatter(audit_formatter)
            self.audit_logger.addHandler(audit_handler)
    
    def debug(self, message: str, **kwargs):
        """Log debug message"""
        self.logger.debug(self._format_message(message, **kwargs))
    
    def info(self, message: str, **kwargs):
        """Log info message"""
        self.logger.info(self._format_message(message, **kwargs))
    
    def warning(self, message: str, **kwargs):
        """Log warning message"""
        self.logger.warning(self._format_message(message, **kwargs))
    
    def error(self, message: str, **kwargs):
        """Log error message"""
        self.logger.error(self._format_message(message, **kwargs))
    
    def critical(self, message: str, **kwargs):
        """Log critical message"""
        self.logger.critical(self._format_message(message, **kwargs))
    
    def log_authorization(self, user: str, scope: str, timestamp: datetime, 
                         result: str = "success"):
        """Log authorization event"""
        event = AuditEvent(
            timestamp=timestamp.isoformat(),
            event_type="authorization",
            user=user,
            action="authorization_check",
            result=result,
            details={"scope": scope}
        )
        
        if self.audit_enabled and self.audit_logger:
            with self.lock:
                self.audit_logger.info(json.dumps(asdict(event)))
    
    def log_scan_start(self, scan_type: str, target: str, user: str):
        """Log scan start event"""
        event = AuditEvent(
            timestamp=datetime.now().isoformat(),
            event_type="scan_start",
            user=user,
            action=f"start_{scan_type}_scan",
            target=target
        )
        
        if self.audit_enabled and self.audit_logger:
            with self.lock:
                self.audit_logger.info(json.dumps(asdict(event)))
    
    def log_scan_complete(self, scan_type: str, target: str, user: str, 
                         findings_count: int = 0):
        """Log scan completion event"""
        event = AuditEvent(
            timestamp=datetime.now().isoformat(),
            event_type="scan_complete",
            user=user,
            action=f"complete_{scan_type}_scan",
            target=target,
            details={"findings_count": findings_count}
        )
        
        if self.audit_enabled and self.audit_logger:
            with self.lock:
                self.audit_logger.info(json.dumps(asdict(event)))
    
    def log_vulnerability_found(self, vulnerability: str, severity: str, 
                               target: str, user: str):
        """Log vulnerability discovery event"""
        event = AuditEvent(
            timestamp=datetime.now().isoformat(),
            event_type="vulnerability_found",
            user=user,
            action="vulnerability_discovery",
            target=target,
            details={"vulnerability": vulnerability, "severity": severity}
        )
        
        if self.audit_enabled and self.audit_logger:
            with self.lock:
                self.audit_logger.warning(json.dumps(asdict(event)))
    
    def _format_message(self, message: str, **kwargs) -> str:
        """Format message with additional context"""
        if kwargs:
            context = " | ".join([f"{k}={v}" for k, v in kwargs.items()])
            return f"{message} | {context}"
        return message