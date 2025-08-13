"""
Cairo MAS Core Package
======================

Core UMAS components for the Cairo Multi-Agent System.
"""

from .ultimate_multi_agent_system import (
    UltimateMultiAgentSystem,
    UltimateAgent,
    AgentRole,
    AgentCapability,
    AgentStatus,
    Task,
    TaskPriority
)

__all__ = [
    'UltimateMultiAgentSystem',
    'UltimateAgent', 
    'AgentRole',
    'AgentCapability',
    'AgentStatus',
    'Task',
    'TaskPriority'
]