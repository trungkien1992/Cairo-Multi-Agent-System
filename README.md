# Cairo Multi-Agent System

A specialized multi-agent system for Cairo smart contract development, security analysis, and optimization. This system integrates with the Ultimate Multi-Agent System (UMAS) to provide comprehensive Cairo development support.

**🎯 Key Achievement**: Provides **real line-by-line Cairo code analysis** instead of generic template responses.

## Features

- **Multi-Agent Architecture**: 5 specialized agents for different aspects of Cairo development
- **Real Code Analysis**: Actual line-by-line Cairo code parsing with specific vulnerability detection
- **Security Auditing**: Finds real issues like missing access control on line 787, arithmetic risks on line 463
- **Workflow Automation**: 5 pre-built workflows for common Cairo development tasks
- **Enterprise Integration**: Redis caching, WebSocket monitoring, Prometheus metrics
- **Production Ready**: Successfully tested with 45,291 characters of real Cairo contracts

## Components

### Specialized Agents

1. **CairoSecurityAgent**: Comprehensive security analysis and vulnerability detection
2. **CairoDevelopmentAgent**: Code generation and development assistance
3. **CairoArchitectureAgent**: Architecture review and design patterns
4. **CairoTestingAgent**: Test generation and quality assurance
5. **CairoRefactoringAgent**: Safe refactoring with impact analysis

### Workflows

- `cairo_security_audit`: Comprehensive security analysis
- `cairo_development_cycle`: Full development lifecycle support
- `cairo_safe_refactoring`: Refactoring with rollback strategies
- `cairo_comprehensive_review`: Multi-expert code review
- `cairo_expert_coordination`: Collaborative decision-making

## Installation

```bash
# Clone the repository
git clone https://github.com/trungkien1992/Cairo-Multi-Agent-System.git
cd Cairo-Multi-Agent-System

# Install dependencies
pip install -r requirements.txt

# Optional: Start Redis for caching
redis-server
```

## Quick Start

```python
from cairo_mas.umas_integration import start_cairo_umas, cairo_security_audit

# Initialize the system
async def main():
    # Start UMAS with Cairo agents
    integration = await start_cairo_umas()
    
    # Run security audit on contracts
    result = await cairo_security_audit(
        contracts=['path/to/contract.cairo'],
        audit_type='comprehensive'
    )
    
    print(f"Vulnerabilities found: {len(result['vulnerabilities'])}")
```

## Real Analysis Example

The system performs actual code analysis, not generic templates:

```
🔍 DIRECT ANALYSIS RESULTS:
Contract: 45291 chars, 1221 lines

Access control issues: 4
  • Line 787: _reentrancy_guard_end() - missing_access_control
  • Line 1099: _unlock_achievement() - missing_access_control

Arithmetic issues: 27
  • Line 463: user.practice_balance = user.practice_balance - ... - arithmetic_risk
  • Line 473: self._update_daily_volume(collateral_amount * leve... - arithmetic_risk
```

## Architecture

```
Cairo-Multi-Agent-System/
├── cairo_mas/
│   ├── __init__.py
│   ├── umas_integration.py      # Core UMAS integration
│   ├── agents/                  # Specialized Cairo agents
│   │   ├── __init__.py
│   │   ├── security_agent.py
│   │   ├── development_agent.py
│   │   ├── architecture_agent.py
│   │   ├── testing_agent.py
│   │   └── refactoring_agent.py
│   └── workflows/               # Cairo workflow templates
│       ├── __init__.py
│       └── cairo_workflows.py
├── tests/                       # Test suite
├── docs/                        # Documentation
├── examples/                    # Usage examples
├── requirements.txt
└── README.md
```

## Requirements

- Python 3.8+
- Redis (optional, for caching)
- UMAS dependencies (websockets, aiohttp, prometheus_client)

## License

MIT License

## Contributing

Contributions are welcome! Please read our contributing guidelines before submitting PRs.

## Acknowledgments

Built on top of the Ultimate Multi-Agent System (UMAS) framework.