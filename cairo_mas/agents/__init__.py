"""
Cairo Agents Package
===================

Specialized agents for Cairo smart contract development and analysis.
Each agent is designed for specific aspects of Cairo development:

- SecurityAgent: Vulnerability detection and security analysis
- DevelopmentAgent: Code generation and development assistance  
- ArchitectureAgent: Architecture review and design patterns
- TestingAgent: Test generation and quality assurance
- RefactoringAgent: Safe refactoring with impact analysis
"""

from .security_agent import CairoSecurityAgent
from .development_agent import CairoDevelopmentAgent

# Import additional agents if available
try:
    from .cairo_architecture_agent import CairoArchitectureAgent
    ARCHITECTURE_AGENT_AVAILABLE = True
except ImportError:
    ARCHITECTURE_AGENT_AVAILABLE = False

try:
    from .cairo_testing_agent import CairoTestingAgent
    TESTING_AGENT_AVAILABLE = True
except ImportError:
    TESTING_AGENT_AVAILABLE = False

try:
    from .cairo_refactoring_agent import CairoRefactoringAgent
    REFACTORING_AGENT_AVAILABLE = True
except ImportError:
    REFACTORING_AGENT_AVAILABLE = False

# Export available agents
__all__ = [
    'CairoSecurityAgent',
    'CairoDevelopmentAgent'
]

if ARCHITECTURE_AGENT_AVAILABLE:
    __all__.append('CairoArchitectureAgent')

if TESTING_AGENT_AVAILABLE:
    __all__.append('CairoTestingAgent')
    
if REFACTORING_AGENT_AVAILABLE:
    __all__.append('CairoRefactoringAgent')