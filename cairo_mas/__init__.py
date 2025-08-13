"""
Cairo Multi-Agent System
========================

A specialized multi-agent system for Cairo smart contract development, security analysis, and optimization.

This package provides:
- Specialized agents for Cairo development tasks
- Real code analysis capabilities (not template responses)
- Comprehensive workflow automation
- Integration with UMAS (Ultimate Multi-Agent System)
"""

__version__ = "1.0.0"
__author__ = "Cairo Multi-Agent System Contributors"
__license__ = "MIT"

# Core imports
from .umas_integration import (
    get_cairo_umas_integration,
    start_cairo_umas,
    cairo_security_audit,
    cairo_code_generation,
    get_cairo_umas_status
)

# Agent imports
from .agents.security_agent import CairoSecurityAgent
from .agents.development_agent import CairoDevelopmentAgent

# Workflow imports
from .workflows.cairo_workflows import get_cairo_workflow_templates

__all__ = [
    # Core functions
    'get_cairo_umas_integration',
    'start_cairo_umas', 
    'cairo_security_audit',
    'cairo_code_generation',
    'get_cairo_umas_status',
    
    # Agents
    'CairoSecurityAgent',
    'CairoDevelopmentAgent',
    
    # Workflows
    'get_cairo_workflow_templates'
]