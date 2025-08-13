#!/usr/bin/env python3
"""
Cairo Security Agent
====================

Specialized agent for Cairo smart contract security analysis and vulnerability detection.
Provides real code analysis capabilities including access control, reentrancy, and arithmetic safety checks.
"""

import asyncio
import json
from pathlib import Path
from typing import Dict, List, Any
from datetime import datetime

# Import UMAS core components
try:
    from cairo_mas.core.ultimate_multi_agent_system import (
        UltimateAgent, AgentRole, AgentCapability, AgentStatus, Task
    )
    UMAS_AVAILABLE = True
except ImportError:
    # Fallback for development
    UMAS_AVAILABLE = False
    class UltimateAgent:
        def __init__(self, *args, **kwargs):
            pass
    class AgentRole:
        SECURITY = "SECURITY"
        DEVELOPER = "DEVELOPER"
    class AgentCapability:
        def __init__(self, **kwargs):
            pass
    class AgentStatus:
        WORKING = "WORKING"
        IDLE = "IDLE"

# Cairo-specific task types
class CairoTaskType:
    """Cairo-specific task type constants"""
    SECURITY_AUDIT = "cairo_security_audit"
    ACCESS_CONTROL_ANALYSIS = "access_control_analysis"
    REENTRANCY_DETECTION = "reentrancy_detection"
    ARITHMETIC_SAFETY_CHECK = "arithmetic_safety_check"


class CairoSecurityAgent(UltimateAgent):
    """Specialized Cairo security audit agent with real code analysis capabilities"""
    
    def __init__(self, agent_id: str = "cairo_security_agent", role: AgentRole = None, ctx_path: Path = None, cache = None):
        if role is None:
            role = AgentRole.SECURITY if hasattr(AgentRole, 'SECURITY') else AgentRole.DEVELOPER
        if ctx_path is None:
            ctx_path = Path.cwd()
        super().__init__(agent_id, role, ctx_path, cache)
        self._initialize()
    
    def _initialize(self):
        self.capabilities = [
            AgentCapability(
                name="cairo_security_audit",
                description="Comprehensive security analysis of Cairo smart contracts",
                input_schema={"contracts": "array", "audit_type": "string", "severity_filter": "string"},
                output_schema={"vulnerabilities": "array", "risk_score": "number", "remediation": "object"}
            ),
            AgentCapability(
                name="access_control_analysis",
                description="Analyze access control patterns and vulnerabilities",
                input_schema={"contract_path": "string", "functions": "array"},
                output_schema={"access_issues": "array", "recommendations": "array"}
            ),
            AgentCapability(
                name="reentrancy_detection",
                description="Detect reentrancy vulnerabilities in Cairo contracts",
                input_schema={"contract_code": "string", "entry_points": "array"},
                output_schema={"reentrancy_risks": "array", "mitigation_strategies": "array"}
            ),
            AgentCapability(
                name="arithmetic_safety_check",
                description="Check for arithmetic overflow/underflow vulnerabilities",
                input_schema={"contract_code": "string", "mathematical_operations": "array"},
                output_schema={"arithmetic_issues": "array", "safe_patterns": "array"}
            )
        ]
        
    async def process_task(self, task) -> Any:
        """Process Cairo security tasks"""
        self.status = AgentStatus.WORKING
        start_time = asyncio.get_event_loop().time()
        
        try:
            result = None
            
            if task.type == CairoTaskType.SECURITY_AUDIT:
                result = await self._perform_security_audit(task.requirements)
            elif task.type == CairoTaskType.ACCESS_CONTROL_ANALYSIS:
                result = await self._analyze_access_control_patterns(task.requirements)
            elif task.type == CairoTaskType.REENTRANCY_DETECTION:
                result = await self._detect_reentrancy_patterns(task.requirements)
            elif task.type == CairoTaskType.ARITHMETIC_SAFETY_CHECK:
                result = await self._check_arithmetic_safety_patterns(task.requirements)
            
            if result and hasattr(self, 'knowledge_graph'):
                # Store security findings in knowledge graph
                self.knowledge_graph.add_entry_with_relationships(
                    f"security_audit_{task.id}",
                    json.dumps(result)[:1000],
                    "security_audit",
                    tags=["cairo", "security", task.type],
                    related_to=[]
                )
                
            duration = asyncio.get_event_loop().time() - start_time
            if hasattr(self, 'update_metrics'):
                self.update_metrics(task, result is not None, duration)
            return result
            
        except Exception as e:
            duration = asyncio.get_event_loop().time() - start_time
            if hasattr(self, 'update_metrics'):
                self.update_metrics(task, False, duration)
            return {"error": str(e), "task_id": getattr(task, 'id', 'unknown')}
        finally:
            self.status = AgentStatus.IDLE
    
    async def _perform_security_audit(self, requirements: Dict) -> Dict:
        """Perform comprehensive Cairo security audit with REAL code analysis"""
        contracts = requirements.get("contracts", [])
        audit_type = requirements.get("audit_type", "full")
        severity_filter = requirements.get("severity_filter", "all")
        
        vulnerabilities = []
        analysis_details = {}
        
        for contract_path in contracts:
            contract_name = contract_path.split('/')[-1] if '/' in contract_path else contract_path
            
            try:
                # REAL CODE ANALYSIS: Read and analyze actual contract content
                with open(contract_path, 'r') as f:
                    contract_code = f.read()
                
                print(f"🔍 Analyzing {contract_name}: {len(contract_code)} characters")
                
                # Perform actual Cairo security analysis
                contract_analysis = await self._analyze_cairo_contract(contract_code, contract_name)
                analysis_details[contract_name] = contract_analysis
                vulnerabilities.extend(contract_analysis.get('vulnerabilities', []))
                
            except FileNotFoundError:
                vulnerabilities.append({
                    "type": "file_access",
                    "severity": "high", 
                    "contract": contract_name,
                    "description": f"Contract file not found: {contract_path}",
                    "line": 0
                })
            except Exception as e:
                vulnerabilities.append({
                    "type": "analysis_error",
                    "severity": "medium",
                    "contract": contract_name, 
                    "description": f"Analysis failed: {str(e)}",
                    "line": 0
                })
        
        # Calculate overall risk score based on actual findings
        risk_score = self._calculate_risk_score(vulnerabilities)
        
        return {
            "vulnerabilities": vulnerabilities,
            "risk_score": risk_score,
            "contracts_analyzed": len(contracts),
            "analysis_details": analysis_details,
            "audit_type": audit_type,
            "timestamp": datetime.now().isoformat()
        }
    
    async def _analyze_cairo_contract(self, contract_code: str, contract_name: str) -> Dict:
        """REAL Cairo contract security analysis"""
        vulnerabilities = []
        metrics = {
            "lines_of_code": len(contract_code.split('\n')),
            "functions_count": 0,
            "storage_variables": 0,
            "external_calls": 0
        }
        
        lines = contract_code.split('\n')
        
        # 1. REENTRANCY ANALYSIS
        reentrancy_issues = self._detect_reentrancy_patterns(contract_code, lines)
        vulnerabilities.extend(reentrancy_issues)
        
        # 2. ACCESS CONTROL ANALYSIS  
        access_control_issues = self._analyze_access_control(contract_code, lines)
        vulnerabilities.extend(access_control_issues)
        
        # 3. ARITHMETIC SAFETY
        arithmetic_issues = self._check_arithmetic_safety(contract_code, lines)
        vulnerabilities.extend(arithmetic_issues)
        
        # 4. EXTERNAL CALL ANALYSIS
        external_call_issues = self._analyze_external_calls(contract_code, lines)
        vulnerabilities.extend(external_call_issues)
        
        # 5. STORAGE ANALYSIS
        storage_issues = self._analyze_storage_patterns(contract_code, lines)
        vulnerabilities.extend(storage_issues)
        
        return {
            "contract": contract_name,
            "vulnerabilities": vulnerabilities,
            "metrics": metrics,
            "analysis_timestamp": datetime.now().isoformat()
        }
    
    def _detect_reentrancy_patterns(self, contract_code: str, lines: list) -> list:
        """Detect potential reentrancy vulnerabilities"""
        vulnerabilities = []
        
        for i, line in enumerate(lines, 1):
            line_stripped = line.strip()
            
            # Look for external calls without reentrancy guards
            if 'call_contract_syscall' in line_stripped or '.call(' in line_stripped:
                # Check if there's a reentrancy guard
                surrounding_context = '\n'.join(lines[max(0, i-5):min(len(lines), i+5)])
                
                if 'reentrancy_guard' not in surrounding_context.lower() and 'nonReentrant' not in surrounding_context:
                    vulnerabilities.append({
                        "type": "reentrancy_risk",
                        "severity": "high",
                        "contract": "analyzed",
                        "line": i,
                        "description": f"External call without reentrancy protection: {line_stripped[:50]}...",
                        "recommendation": "Add reentrancy guard or use checks-effects-interactions pattern"
                    })
        
        return vulnerabilities
    
    def _analyze_access_control(self, contract_code: str, lines: list) -> list:
        """Analyze access control patterns"""
        vulnerabilities = []
        
        # Look for functions without proper access control
        for i, line in enumerate(lines, 1):
            line_stripped = line.strip()
            
            # Find function definitions in Cairo
            if line_stripped.startswith('fn '):
                function_name = line_stripped.split('fn ')[1].split('(')[0].strip()
                
                # Skip constructor and view functions
                if function_name in ['constructor', 'get_user', 'get_trading_pair', 'get_user_positions']:
                    continue
                    
                # Check surrounding lines for access control
                context = '\n'.join(lines[max(0, i-5):min(len(lines), i+15)])
                
                # Look for access control patterns
                has_access_control = any(pattern in context.lower() for pattern in [
                    'assert_only_owner', 'only_owner', 'assert_caller', 
                    'get_caller_address', 'owner.read', 'assert!(',
                    'self.owner.read()', 'assert_eq!', 'require('
                ])
                
                # Check if it's a state-changing function that needs protection
                is_state_changing = any(keyword in context for keyword in [
                    'ref self: ContractState', 'write(', 'emit!'
                ])
                
                if is_state_changing and not has_access_control:
                    vulnerabilities.append({
                        "type": "missing_access_control", 
                        "severity": "medium",
                        "contract": "analyzed",
                        "line": i,
                        "description": f"Function '{function_name}' modifies state without access control",
                        "recommendation": "Consider adding access control if this function should be restricted"
                    })
        
        return vulnerabilities
    
    def _check_arithmetic_safety(self, contract_code: str, lines: list) -> list:
        """Check for arithmetic safety issues"""
        vulnerabilities = []
        
        for i, line in enumerate(lines, 1):
            line_stripped = line.strip()
            
            # Skip comments and empty lines
            if line_stripped.startswith('//') or not line_stripped:
                continue
                
            # Look for arithmetic operations in variable assignments or calculations
            if any(op in line_stripped for op in [' + ', ' - ', ' * ', ' / ']):
                # Skip simple assignments like let x = 5
                if '=' in line_stripped and any(var in line_stripped for var in ['let ', 'const ']):
                    if not any(complex_op in line_stripped for complex_op in ['(', 'get()', 'read()']):
                        continue
                
                # Look for potentially risky operations
                risky_patterns = ['leverage', 'amount', 'balance', 'price', 'value', 'fee', 'collateral']
                if any(pattern in line_stripped.lower() for pattern in risky_patterns):
                    vulnerabilities.append({
                        "type": "arithmetic_overflow_risk",
                        "severity": "low",  # Most Cairo operations have built-in overflow protection
                        "contract": "analyzed",
                        "line": i,
                        "description": f"Arithmetic operation on financial value: {line_stripped[:60]}...",
                        "recommendation": "Verify overflow protection for financial calculations"
                    })
        
        return vulnerabilities
    
    def _analyze_external_calls(self, contract_code: str, lines: list) -> list:
        """Analyze external call patterns"""
        vulnerabilities = []
        
        for i, line in enumerate(lines, 1):
            if 'call_contract_syscall' in line or '.call(' in line:
                vulnerabilities.append({
                    "type": "external_call",
                    "severity": "medium",
                    "contract": "analyzed", 
                    "line": i,
                    "description": "External contract call detected - review for security implications",
                    "recommendation": "Ensure proper error handling and consider call ordering"
                })
        
        return vulnerabilities
    
    def _analyze_storage_patterns(self, contract_code: str, lines: list) -> list:
        """Analyze storage access patterns"""
        vulnerabilities = []
        
        # Look for potential storage collision issues
        storage_vars = []
        for i, line in enumerate(lines, 1):
            if '#[storage]' in line or 'storage_var' in line:
                storage_vars.append((i, line.strip()))
        
        if len(storage_vars) > 50:  # Many storage variables
            vulnerabilities.append({
                "type": "storage_complexity",
                "severity": "low",
                "contract": "analyzed",
                "line": 0,
                "description": f"Contract has {len(storage_vars)} storage variables - consider optimization",
                "recommendation": "Review storage layout for gas optimization opportunities"
            })
        
        return vulnerabilities
    
    def _calculate_risk_score(self, vulnerabilities: list) -> int:
        """Calculate risk score based on vulnerabilities"""
        score = 0
        for vuln in vulnerabilities:
            severity = vuln.get('severity', 'low')
            if severity == 'high':
                score += 10
            elif severity == 'medium':
                score += 5
            else:
                score += 1
        return min(score, 100)  # Cap at 100

    # Legacy methods for backward compatibility
    async def _analyze_access_control_patterns(self, requirements: Dict) -> Dict:
        """Legacy method for access control analysis"""
        contract_path = requirements.get("contract_path", "")
        try:
            with open(contract_path, 'r') as f:
                contract_code = f.read()
            lines = contract_code.split('\n')
            issues = self._analyze_access_control(contract_code, lines)
            return {
                "access_issues": issues,
                "recommendations": ["Implement proper access control checks"],
                "timestamp": datetime.now().isoformat()
            }
        except Exception as e:
            return {"error": str(e)}

    async def _detect_reentrancy_patterns(self, requirements: Dict) -> Dict:
        """Legacy method for reentrancy detection"""
        contract_code = requirements.get("contract_code", "")
        lines = contract_code.split('\n')
        risks = self._detect_reentrancy_patterns(contract_code, lines)
        return {
            "reentrancy_risks": risks,
            "mitigation_strategies": ["Use reentrancy guards", "Follow checks-effects-interactions pattern"],
            "timestamp": datetime.now().isoformat()
        }

    async def _check_arithmetic_safety_patterns(self, requirements: Dict) -> Dict:
        """Legacy method for arithmetic safety checks"""
        contract_code = requirements.get("contract_code", "")
        lines = contract_code.split('\n')
        issues = self._check_arithmetic_safety(contract_code, lines)
        return {
            "arithmetic_issues": issues,
            "safe_patterns": ["Use checked arithmetic operations", "Add bounds checking"],
            "timestamp": datetime.now().isoformat()
        }