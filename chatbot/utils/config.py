"""
Configuration Management Module

Provides secure configuration handling for the security agent with
proper validation and security boundaries.
"""

import json
import os
from typing import Any, Dict, Optional
from pathlib import Path
from dataclasses import dataclass


@dataclass
class SecurityConfig:
    """
    Secure configuration management for the cybersecurity agent
    """
    
    def __init__(self, config_path: str = None):
        """Initialize configuration from file or defaults"""
        self._config = {}
        self._config_path = config_path or "config/config.json"
        self._load_config()
        self._validate_config()
    
    def _load_config(self):
        """Load configuration from file or create default"""
        config_file = Path(self._config_path)
        
        if config_file.exists():
            try:
                with open(config_file, 'r') as f:
                    self._config = json.load(f)
            except (json.JSONDecodeError, IOError) as e:
                print(f"Warning: Could not load config file: {e}")
                self._create_default_config()
        else:
            self._create_default_config()
    
    def _create_default_config(self):
        """Create default configuration"""
        self._config = {
            "core": {
                "max_workers": 4,
                "timeout": 300,
                "rate_limit": 10  # requests per minute
            },
            "logging": {
                "level": "INFO",
                "file": "logs/security_agent.log",
                "audit_log": True,
                "max_file_size": 10485760,  # 10MB
                "backup_count": 5
            },
            "authorization": {
                "authorized": False,  # Must be explicitly set to True
                "user": "unknown",
                "scope": "general",
                "require_confirmation": True
            },
            "reconnaissance": {
                "enabled": True,
                "methods": ["port_scan", "service_detection", "os_detection"],
                "timeout": 30,
                "max_targets": 100,
                "rate_limit": 5
            },
            "vulnerability_scanning": {
                "enabled": True,
                "scan_types": ["port_based", "service_based", "config_check"],
                "timeout": 60,
                "max_concurrent": 5,
                "severity_threshold": "medium"
            },
            "testing_framework": {
                "enabled": True,
                "test_types": ["auth_bypass", "input_validation", "session_management"],
                "timeout": 45,
                "safe_mode": True
            },
            "security": {
                "allowed_targets": [],  # Empty means only localhost
                "blocked_targets": ["127.0.0.1", "::1"],
                "max_scan_duration": 3600,  # 1 hour
                "require_https": True
            },
            "output": {
                "format": "json",
                "directory": "output",
                "include_timestamps": True,
                "anonymize_logs": True
            }
        }
        
        # Save default config
        self._save_config()
    
    def _save_config(self):
        """Save current configuration to file"""
        config_file = Path(self._config_path)
        config_file.parent.mkdir(parents=True, exist_ok=True)
        
        try:
            with open(config_file, 'w') as f:
                json.dump(self._config, f, indent=2)
        except IOError as e:
            print(f"Warning: Could not save config file: {e}")
    
    def _validate_config(self):
        """Validate configuration for security and consistency"""
        # Check authorization settings
        auth = self._config.get("authorization", {})
        if not auth.get("authorized", False):
            print("⚠️  WARNING: Agent is not authorized for use!")
            print("   Set 'authorization.authorized' to true in config to enable.")
        
        # Validate security settings
        security = self._config.get("security", {})
        if not security.get("allowed_targets"):
            print("ℹ️  Info: No specific targets allowed - limited to localhost only")
        
        # Validate paths
        self._validate_paths()
    
    def _validate_paths(self):
        """Validate and ensure necessary directories exist"""
        paths_to_check = [
            self._config.get("logging", {}).get("file", "").split("/")[0],
            self._config.get("output", {}).get("directory", "output")
        ]
        
        for path in paths_to_check:
            if path:
                Path(path).mkdir(parents=True, exist_ok=True)
    
    def get(self, key: str, default: Any = None) -> Any:
        """
        Get configuration value using dot notation
        
        Args:
            key: Configuration key using dot notation (e.g., 'logging.level')
            default: Default value if key not found
            
        Returns:
            Configuration value or default
        """
        keys = key.split('.')
        value = self._config
        
        for k in keys:
            if isinstance(value, dict) and k in value:
                value = value[k]
            else:
                return default
        
        return value
    
    def set(self, key: str, value: Any):
        """
        Set configuration value using dot notation
        
        Args:
            key: Configuration key using dot notation
            value: Value to set
        """
        keys = key.split('.')
        config = self._config
        
        # Navigate to the parent dictionary
        for k in keys[:-1]:
            if k not in config:
                config[k] = {}
            config = config[k]
        
        # Set the value
        config[keys[-1]] = value
        self._save_config()
    
    def is_authorized(self) -> bool:
        """Check if agent is properly authorized"""
        auth = self._config.get("authorization", {})
        return auth.get("authorized", False) and auth.get("user") != "unknown"
    
    def get_allowed_targets(self) -> list:
        """Get list of allowed target addresses"""
        return self._config.get("security", {}).get("allowed_targets", [])
    
    def is_target_allowed(self, target: str) -> bool:
        """
        Check if target is allowed for scanning
        
        Args:
            target: Target address to check
            
        Returns:
            Boolean indicating if target is allowed
        """
        security = self._config.get("security", {})
        blocked = security.get("blocked_targets", [])
        allowed = security.get("allowed_targets", [])
        
        # Check if explicitly blocked
        if target in blocked:
            return False
        
        # If no specific allowed list, only allow localhost
        if not allowed:
            return target in ["127.0.0.1", "localhost", "::1"]
        
        # Check if in allowed list
        return target in allowed
    
    def get_rate_limit(self, component: str) -> int:
        """Get rate limit for specific component"""
        component_config = self._config.get(component, {})
        return component_config.get("rate_limit", 10)
    
    def get_timeout(self, component: str) -> int:
        """Get timeout for specific component"""
        component_config = self._config.get(component, {})
        return component_config.get("timeout", 30)