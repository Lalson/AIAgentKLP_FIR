import logging
import logging.handlers
import os
import sys
from datetime import datetime
from pathlib import Path

# Create logs directory
logs_dir = Path("logs")
logs_dir.mkdir(exist_ok=True)

# Log format for structured logging
LOG_FORMAT = {
    "timestamp": "%(asctime)s",
    "level": "%(levelname)s",
    "logger": "%(name)s",
    "module": "%(module)s",
    "function": "%(funcName)s",
    "line": "%(lineno)d",
    "message": "%(message)s",
    "request_id": "%(request_id)s" if hasattr(logging.LogRecord, 'request_id') else "",
    "user_id": "%(user_id)s" if hasattr(logging.LogRecord, 'user_id') else "",
    "ip_address": "%(ip_address)s" if hasattr(logging.LogRecord, 'ip_address') else "",
}

# Custom formatter for structured logging
class StructuredFormatter(logging.Formatter):
    def format(self, record):
        # Add custom fields if they don't exist
        if not hasattr(record, 'request_id'):
            record.request_id = getattr(record, 'request_id', 'N/A')
        if not hasattr(record, 'user_id'):
            record.user_id = getattr(record, 'user_id', 'N/A')
        if not hasattr(record, 'ip_address'):
            record.ip_address = getattr(record, 'ip_address', 'N/A')
        
        # Format the log message
        log_entry = {
            "timestamp": self.formatTime(record),
            "level": record.levelname,
            "logger": record.name,
            "module": record.module,
            "function": record.funcName,
            "line": record.lineno,
            "message": record.getMessage(),
            "request_id": record.request_id,
            "user_id": record.user_id,
            "ip_address": record.ip_address,
        }
        
        return f"{log_entry['timestamp']} | {log_entry['level']} | {log_entry['logger']} | {log_entry['module']}.{log_entry['function']}:{log_entry['line']} | {log_entry['message']} | RequestID: {log_entry['request_id']} | UserID: {log_entry['user_id']} | IP: {log_entry['ip_address']}"

# Configure logging
def setup_logging(environment="development", log_level="INFO"):
    """Setup logging configuration for the application"""
    
    # Get log level
    numeric_level = getattr(logging, log_level.upper(), logging.INFO)
    
    # Create root logger
    root_logger = logging.getLogger()
    root_logger.setLevel(numeric_level)
    
    # Clear existing handlers
    root_logger.handlers.clear()
    
    # Console handler
    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setLevel(numeric_level)
    console_formatter = StructuredFormatter()
    console_handler.setFormatter(console_formatter)
    root_logger.addHandler(console_handler)
    
    # File handlers for different log levels
    if environment == "production":
        # Application logs
        app_handler = logging.handlers.RotatingFileHandler(
            logs_dir / "app.log",
            maxBytes=10*1024*1024,  # 10MB
            backupCount=5
        )
        app_handler.setLevel(logging.INFO)
        app_handler.setFormatter(console_formatter)
        root_logger.addHandler(app_handler)
        
        # Error logs
        error_handler = logging.handlers.RotatingFileHandler(
            logs_dir / "error.log",
            maxBytes=10*1024*1024,  # 10MB
            backupCount=5
        )
        error_handler.setLevel(logging.ERROR)
        error_handler.setFormatter(console_formatter)
        root_logger.addHandler(error_handler)
        
        # Access logs
        access_handler = logging.handlers.RotatingFileHandler(
            logs_dir / "access.log",
            maxBytes=10*1024*1024,  # 10MB
            backupCount=5
        )
        access_handler.setLevel(logging.INFO)
        access_handler.setFormatter(console_formatter)
        root_logger.addHandler(access_handler)
        
        # Security logs
        security_handler = logging.handlers.RotatingFileHandler(
            logs_dir / "security.log",
            maxBytes=10*1024*1024,  # 10MB
            backupCount=5
        )
        security_handler.setLevel(logging.WARNING)
        security_handler.setFormatter(console_formatter)
        root_logger.addHandler(security_handler)
    
    # Set specific logger levels
    logging.getLogger("uvicorn").setLevel(logging.WARNING)
    logging.getLogger("uvicorn.access").setLevel(logging.WARNING)
    logging.getLogger("firebase_admin").setLevel(logging.WARNING)
    logging.getLogger("google.cloud").setLevel(logging.WARNING)
    logging.getLogger("transformers").setLevel(logging.WARNING)
    logging.getLogger("torch").setLevel(logging.WARNING)
    
    # Create application logger
    app_logger = logging.getLogger("kerala_police_fir_api")
    app_logger.setLevel(numeric_level)
    
    return app_logger

# Logging middleware for FastAPI
class LoggingMiddleware:
    def __init__(self, app):
        self.app = app
        self.logger = logging.getLogger("kerala_police_fir_api.middleware")
    
    async def __call__(self, scope, receive, send):
        if scope["type"] == "http":
            # Extract request information
            headers = dict(scope.get("headers", []))
            request_id = headers.get(b"x-request-id", b"").decode()
            user_agent = headers.get(b"user-agent", b"").decode()
            client_ip = scope.get("client", ("", ""))[0]
            
            # Log request
            self.logger.info(
                f"Request started: {scope['method']} {scope['path']}",
                extra={
                    "request_id": request_id,
                    "ip_address": client_ip,
                    "user_agent": user_agent,
                    "method": scope["method"],
                    "path": scope["path"],
                }
            )
            
            # Track response
            async def send_wrapper(message):
                if message["type"] == "http.response.start":
                    status_code = message["status"]
                    self.logger.info(
                        f"Request completed: {scope['method']} {scope['path']} - {status_code}",
                        extra={
                            "request_id": request_id,
                            "ip_address": client_ip,
                            "status_code": status_code,
                            "method": scope["method"],
                            "path": scope["path"],
                        }
                    )
                await send(message)
            
            await self.app(scope, receive, send_wrapper)
        else:
            await self.app(scope, receive, send)

# Performance monitoring
class PerformanceMonitor:
    def __init__(self):
        self.logger = logging.getLogger("kerala_police_fir_api.performance")
    
    def log_request_time(self, path: str, method: str, duration: float, status_code: int, user_id: str = None):
        """Log request performance metrics"""
        self.logger.info(
            f"Request performance: {method} {path} - {duration:.3f}s - {status_code}",
            extra={
                "path": path,
                "method": method,
                "duration": duration,
                "status_code": status_code,
                "user_id": user_id or "anonymous",
                "performance_metric": True,
            }
        )
    
    def log_model_performance(self, model_name: str, operation: str, duration: float, input_size: int = None):
        """Log model performance metrics"""
        self.logger.info(
            f"Model performance: {model_name} - {operation} - {duration:.3f}s",
            extra={
                "model_name": model_name,
                "operation": operation,
                "duration": duration,
                "input_size": input_size,
                "performance_metric": True,
            }
        )

# Security logging
class SecurityLogger:
    def __init__(self):
        self.logger = logging.getLogger("kerala_police_fir_api.security")
    
    def log_authentication_attempt(self, user_id: str, success: bool, ip_address: str, user_agent: str):
        """Log authentication attempts"""
        status = "SUCCESS" if success else "FAILED"
        self.logger.warning(
            f"Authentication {status}: User {user_id} from {ip_address}",
            extra={
                "event_type": "authentication",
                "user_id": user_id,
                "success": success,
                "ip_address": ip_address,
                "user_agent": user_agent,
            }
        )
    
    def log_rate_limit_exceeded(self, ip_address: str, endpoint: str):
        """Log rate limit violations"""
        self.logger.warning(
            f"Rate limit exceeded: {ip_address} for {endpoint}",
            extra={
                "event_type": "rate_limit",
                "ip_address": ip_address,
                "endpoint": endpoint,
            }
        )
    
    def log_suspicious_activity(self, ip_address: str, activity_type: str, details: str):
        """Log suspicious activities"""
        self.logger.error(
            f"Suspicious activity detected: {activity_type} from {ip_address}",
            extra={
                "event_type": "suspicious_activity",
                "ip_address": ip_address,
                "activity_type": activity_type,
                "details": details,
            }
        )

# Initialize global instances
performance_monitor = PerformanceMonitor()
security_logger = SecurityLogger() 