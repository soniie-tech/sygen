"""
SyGen - A Python Scaffolding Tool
Built by Sally
Version: 1.0.0
"""

from .generator import Generator
from .commands import (
    generate_react_component,
    generate_fastapi_endpoint,
    generate_crud,
    inject_into_file
)

__version__ = "1.0.0"
__author__ = "Sally"
