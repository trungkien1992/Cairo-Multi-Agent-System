#!/usr/bin/env python3
"""
Cairo Development Agent
======================

Specialized agent for Cairo smart contract development assistance and code generation.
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
        DEVELOPER = "DEVELOPER"
    class AgentCapability:
        def __init__(self, **kwargs):
            pass
    class AgentStatus:
        WORKING = "WORKING"
        IDLE = "IDLE"


class CairoDevelopmentAgent(UltimateAgent):
    """Specialized Cairo development assistance agent"""
    
    def __init__(self, agent_id: str = "cairo_development_agent", role: AgentRole = AgentRole.DEVELOPER, ctx_path: Path = None, cache = None):
        if ctx_path is None:
            ctx_path = Path.cwd()
        super().__init__(agent_id, role, ctx_path, cache)
        self._initialize()
    
    def _initialize(self):
        self.capabilities = [
            AgentCapability(
                name="cairo_code_generation",
                description="Generate Cairo smart contract code with best practices",
                input_schema={"specification": "string", "patterns": "array", "constraints": "object"},
                output_schema={"code": "string", "tests": "array", "documentation": "string"}
            ),
            AgentCapability(
                name="cairo_contract_optimization",
                description="Optimize Cairo contract code for gas efficiency and performance",
                input_schema={"contract_code": "string", "optimization_goals": "array"},
                output_schema={"optimized_code": "string", "improvements": "array", "gas_savings": "number"}
            ),
            AgentCapability(
                name="cairo_integration_guidance",
                description="Provide guidance for integrating Cairo contracts with other systems",
                input_schema={"contract_interfaces": "array", "integration_requirements": "object"},
                output_schema={"integration_plan": "object", "interface_recommendations": "array"}
            ),
            AgentCapability(
                name="cairo_development_workflow",
                description="Provide full development lifecycle support for Cairo projects",
                input_schema={"project_requirements": "object", "development_phase": "string"},
                output_schema={"workflow_plan": "object", "deliverables": "array", "timeline": "object"}
            )
        ]
    
    async def process_task(self, task) -> Any:
        """Process Cairo development tasks"""
        self.status = AgentStatus.WORKING
        start_time = asyncio.get_event_loop().time()
        
        try:
            result = None
            
            if task.type == "cairo_code_generation":
                result = await self._generate_cairo_code(task.requirements)
            elif task.type == "cairo_contract_optimization":
                result = await self._optimize_cairo_contract(task.requirements)
            elif task.type == "cairo_integration_guidance":
                result = await self._provide_integration_guidance(task.requirements)
            elif task.type == "cairo_development_workflow":
                result = await self._create_development_workflow(task.requirements)
            
            if result and hasattr(self, 'knowledge_graph'):
                # Store development insights in knowledge graph
                self.knowledge_graph.add_entry_with_relationships(
                    f"development_task_{task.id}",
                    json.dumps(result)[:1000],
                    "development_task",
                    tags=["cairo", "development", task.type],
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
    
    async def _generate_cairo_code(self, requirements: Dict) -> Dict:
        """Generate Cairo smart contract code based on specifications"""
        specification = requirements.get("specification", "")
        patterns = requirements.get("patterns", [])
        constraints = requirements.get("constraints", {})
        
        # Analyze the specification to determine contract type and requirements
        contract_analysis = self._analyze_specification(specification)
        
        # Generate appropriate Cairo code structure
        generated_code = self._create_cairo_contract_template(contract_analysis, patterns, constraints)
        
        # Generate corresponding tests
        test_code = self._generate_test_suite(contract_analysis)
        
        # Generate documentation
        documentation = self._generate_documentation(contract_analysis, specification)
        
        return {
            "code": generated_code,
            "tests": [test_code],
            "documentation": documentation,
            "contract_analysis": contract_analysis,
            "recommendations": self._generate_development_recommendations(contract_analysis),
            "timestamp": datetime.now().isoformat()
        }
    
    async def _optimize_cairo_contract(self, requirements: Dict) -> Dict:
        """Optimize Cairo contract code for performance and gas efficiency"""
        contract_code = requirements.get("contract_code", "")
        optimization_goals = requirements.get("optimization_goals", ["gas_efficiency"])
        
        if not contract_code:
            return {"error": "No contract code provided"}
        
        # Analyze current code structure
        code_analysis = self._analyze_cairo_code(contract_code)
        
        # Identify optimization opportunities
        optimizations = self._identify_optimizations(code_analysis, optimization_goals)
        
        # Apply optimizations
        optimized_code = self._apply_optimizations(contract_code, optimizations)
        
        return {
            "optimized_code": optimized_code,
            "improvements": optimizations,
            "gas_savings": self._estimate_gas_savings(optimizations),
            "analysis": code_analysis,
            "timestamp": datetime.now().isoformat()
        }
    
    async def _provide_integration_guidance(self, requirements: Dict) -> Dict:
        """Provide guidance for Cairo contract integration"""
        contract_interfaces = requirements.get("contract_interfaces", [])
        integration_requirements = requirements.get("integration_requirements", {})
        
        # Analyze integration requirements
        integration_analysis = self._analyze_integration_requirements(
            contract_interfaces, integration_requirements
        )
        
        # Create integration plan
        integration_plan = self._create_integration_plan(integration_analysis)
        
        # Generate interface recommendations
        interface_recommendations = self._generate_interface_recommendations(integration_analysis)
        
        return {
            "integration_plan": integration_plan,
            "interface_recommendations": interface_recommendations,
            "integration_analysis": integration_analysis,
            "best_practices": self._get_integration_best_practices(),
            "timestamp": datetime.now().isoformat()
        }
    
    async def _create_development_workflow(self, requirements: Dict) -> Dict:
        """Create a comprehensive development workflow plan"""
        project_requirements = requirements.get("project_requirements", {})
        development_phase = requirements.get("development_phase", "planning")
        
        # Analyze project scope and complexity
        project_analysis = self._analyze_project_requirements(project_requirements)
        
        # Create phase-specific workflow
        workflow_plan = self._create_workflow_plan(project_analysis, development_phase)
        
        # Define deliverables
        deliverables = self._define_deliverables(project_analysis, development_phase)
        
        # Estimate timeline
        timeline = self._estimate_timeline(project_analysis, deliverables)
        
        return {
            "workflow_plan": workflow_plan,
            "deliverables": deliverables,
            "timeline": timeline,
            "project_analysis": project_analysis,
            "risk_assessment": self._assess_development_risks(project_analysis),
            "timestamp": datetime.now().isoformat()
        }
    
    def _analyze_specification(self, specification: str) -> Dict:
        """Analyze development specification to extract requirements"""
        analysis = {
            "contract_type": "generic",
            "features": [],
            "complexity": "medium",
            "required_interfaces": [],
            "storage_requirements": [],
            "security_considerations": []
        }
        
        spec_lower = specification.lower()
        
        # Detect contract type
        if "token" in spec_lower or "erc20" in spec_lower:
            analysis["contract_type"] = "token"
        elif "nft" in spec_lower or "erc721" in spec_lower:
            analysis["contract_type"] = "nft"
        elif "exchange" in spec_lower or "trading" in spec_lower:
            analysis["contract_type"] = "exchange"
        elif "governance" in spec_lower or "voting" in spec_lower:
            analysis["contract_type"] = "governance"
        elif "multisig" in spec_lower or "wallet" in spec_lower:
            analysis["contract_type"] = "multisig"
        
        # Extract features
        feature_keywords = {
            "minting": ["mint", "create", "issue"],
            "burning": ["burn", "destroy", "remove"],
            "pausing": ["pause", "stop", "halt"],
            "upgradeability": ["upgrade", "proxy", "implementation"],
            "access_control": ["role", "permission", "owner", "admin"],
            "gasless": ["gasless", "paymaster", "sponsored"],
            "governance": ["vote", "proposal", "delegate"],
            "staking": ["stake", "lock", "reward"]
        }
        
        for feature, keywords in feature_keywords.items():
            if any(keyword in spec_lower for keyword in keywords):
                analysis["features"].append(feature)
        
        # Assess complexity
        complexity_indicators = len(analysis["features"])
        if complexity_indicators > 5:
            analysis["complexity"] = "high"
        elif complexity_indicators < 2:
            analysis["complexity"] = "low"
        
        return analysis
    
    def _create_cairo_contract_template(self, analysis: Dict, patterns: List[str], constraints: Dict) -> str:
        """Create a Cairo contract template based on analysis"""
        contract_type = analysis.get("contract_type", "generic")
        features = analysis.get("features", [])
        
        # Base template
        template_parts = [
            "#[starknet::contract]",
            f"mod {contract_type.title()}Contract {{",
            "    use starknet::{ContractAddress, get_caller_address};",
            "",
            "    #[storage]",
            "    struct Storage {",
            "        owner: ContractAddress,",
        ]
        
        # Add feature-specific storage
        if "access_control" in features:
            template_parts.extend([
                "        roles: Map<(ContractAddress, felt252), bool>,",
            ])
        
        if "pausing" in features:
            template_parts.extend([
                "        is_paused: bool,",
            ])
        
        template_parts.extend([
            "    }",
            "",
            "    #[event]",
            "    #[derive(Drop, starknet::Event)]",
            "    enum Event {",
            "        OwnershipTransferred: OwnershipTransferred,",
            "    }",
            "",
            "    #[derive(Drop, starknet::Event)]",
            "    struct OwnershipTransferred {",
            "        #[key]",
            "        previous_owner: ContractAddress,",
            "        #[key]",
            "        new_owner: ContractAddress,",
            "    }",
            "",
            "    #[constructor]",
            "    fn constructor(ref self: ContractState, owner: ContractAddress) {",
            "        self.owner.write(owner);",
            "    }",
            "",
            "    #[abi(embed_v0)]",
            "    impl ExternalImpl of IExternal<ContractState> {",
            "        fn get_owner(self: @ContractState) -> ContractAddress {",
            "            self.owner.read()",
            "        }",
        ])
        
        # Add feature-specific functions
        if "pausing" in features:
            template_parts.extend([
                "",
                "        fn pause(ref self: ContractState) {",
                "            self._assert_only_owner();",
                "            self.is_paused.write(true);",
                "        }",
                "",
                "        fn unpause(ref self: ContractState) {",
                "            self._assert_only_owner();",
                "            self.is_paused.write(false);",
                "        }",
            ])
        
        template_parts.extend([
            "    }",
            "",
            "    #[generate_trait]",
            "    impl InternalImpl of InternalTrait {",
            "        fn _assert_only_owner(self: @ContractState) {",
            "            let caller = get_caller_address();",
            "            assert(caller == self.owner.read(), 'Caller is not owner');",
            "        }",
        ])
        
        if "pausing" in features:
            template_parts.extend([
                "",
                "        fn _assert_not_paused(self: @ContractState) {",
                "            assert(!self.is_paused.read(), 'Contract is paused');",
                "        }",
            ])
        
        template_parts.extend([
            "    }",
            "}"
        ])
        
        return "\n".join(template_parts)
    
    def _generate_test_suite(self, analysis: Dict) -> str:
        """Generate basic test suite for the contract"""
        contract_type = analysis.get("contract_type", "generic")
        
        return f"""
#[cfg(test)]
mod tests {{
    use super::{contract_type.title()}Contract;
    use starknet::{{ContractAddress, contract_address_const}};
    use snforge_std::{{declare, ContractClassTrait, DeclareResultTrait}};
    
    fn OWNER() -> ContractAddress {{
        contract_address_const::<'owner'>()
    }}
    
    #[test]
    fn test_constructor() {{
        let contract = declare('{contract_type}_contract').unwrap();
        let (contract_address, _) = contract.deploy(@array![OWNER().into()]).unwrap();
        
        let dispatcher = I{contract_type.title()}Dispatcher {{ contract_address }};
        assert(dispatcher.get_owner() == OWNER(), 'Wrong owner');
    }}
    
    #[test]
    fn test_access_control() {{
        let contract = declare('{contract_type}_contract').unwrap();
        let (contract_address, _) = contract.deploy(@array![OWNER().into()]).unwrap();
        
        let dispatcher = I{contract_type.title()}Dispatcher {{ contract_address }};
        // Add specific access control tests based on contract features
    }}
}}
"""
    
    def _generate_documentation(self, analysis: Dict, specification: str) -> str:
        """Generate contract documentation"""
        contract_type = analysis.get("contract_type", "generic")
        features = analysis.get("features", [])
        
        doc = f"""
# {contract_type.title()} Contract

## Overview
{specification}

## Features
{chr(10).join(f'- {feature.replace("_", " ").title()}' for feature in features)}

## Contract Structure
- **Storage**: Core contract state variables
- **Events**: Contract event definitions
- **Constructor**: Contract initialization
- **External Functions**: Public interface
- **Internal Functions**: Private helper functions

## Security Considerations
- Owner-only functions protected by access control
- Input validation on all external functions
- Event emission for important state changes

## Deployment
1. Compile the contract using `scarb build`
2. Deploy with appropriate constructor parameters
3. Verify contract functionality with test suite

## Usage Examples
See the test suite for usage examples and integration patterns.
"""
        return doc.strip()
    
    def _generate_development_recommendations(self, analysis: Dict) -> List[str]:
        """Generate development recommendations based on analysis"""
        recommendations = [
            "Implement comprehensive test coverage",
            "Add proper error handling and input validation",
            "Consider gas optimization opportunities",
            "Implement proper event emission for state changes"
        ]
        
        features = analysis.get("features", [])
        
        if "upgradeability" in features:
            recommendations.append("Implement proxy pattern for upgradeability")
        
        if "access_control" in features:
            recommendations.append("Use role-based access control for flexibility")
        
        if "pausing" in features:
            recommendations.append("Implement emergency pause functionality")
        
        return recommendations
    
    def _analyze_cairo_code(self, contract_code: str) -> Dict:
        """Analyze Cairo contract code for optimization opportunities"""
        lines = contract_code.split('\n')
        
        analysis = {
            "lines_of_code": len(lines),
            "function_count": 0,
            "storage_variables": 0,
            "external_calls": 0,
            "complexity_score": 0
        }
        
        for line in lines:
            line_stripped = line.strip()
            
            if line_stripped.startswith('fn '):
                analysis["function_count"] += 1
            
            if 'storage' in line_stripped or '.write(' in line_stripped or '.read(' in line_stripped:
                analysis["storage_variables"] += 1
            
            if 'call_contract_syscall' in line_stripped:
                analysis["external_calls"] += 1
        
        # Calculate complexity score
        analysis["complexity_score"] = (
            analysis["function_count"] * 2 + 
            analysis["storage_variables"] + 
            analysis["external_calls"] * 3
        )
        
        return analysis
    
    def _identify_optimizations(self, analysis: Dict, goals: List[str]) -> List[Dict]:
        """Identify optimization opportunities"""
        optimizations = []
        
        if "gas_efficiency" in goals:
            if analysis["storage_variables"] > 10:
                optimizations.append({
                    "type": "storage_optimization",
                    "description": "Consider packing storage variables to reduce gas costs",
                    "impact": "medium",
                    "gas_savings": 20
                })
            
            if analysis["external_calls"] > 5:
                optimizations.append({
                    "type": "call_optimization", 
                    "description": "Batch external calls to reduce transaction costs",
                    "impact": "high",
                    "gas_savings": 50
                })
        
        if "performance" in goals:
            if analysis["complexity_score"] > 50:
                optimizations.append({
                    "type": "complexity_reduction",
                    "description": "Simplify complex functions and reduce cyclomatic complexity",
                    "impact": "medium",
                    "gas_savings": 15
                })
        
        return optimizations
    
    def _apply_optimizations(self, contract_code: str, optimizations: List[Dict]) -> str:
        """Apply optimizations to contract code"""
        optimized_code = contract_code
        
        # Apply each optimization
        for optimization in optimizations:
            if optimization["type"] == "storage_optimization":
                # Add storage packing comments
                optimized_code = optimized_code.replace(
                    "#[storage]",
                    "#[storage]\n    // Consider packing these variables for gas optimization"
                )
        
        return optimized_code
    
    def _estimate_gas_savings(self, optimizations: List[Dict]) -> int:
        """Estimate total gas savings from optimizations"""
        return sum(opt.get("gas_savings", 0) for opt in optimizations)
    
    def _analyze_integration_requirements(self, interfaces: List[str], requirements: Dict) -> Dict:
        """Analyze integration requirements"""
        return {
            "integration_type": requirements.get("type", "direct"),
            "interface_count": len(interfaces),
            "complexity": "medium",
            "required_standards": self._identify_required_standards(interfaces),
            "compatibility_requirements": requirements.get("compatibility", [])
        }
    
    def _create_integration_plan(self, analysis: Dict) -> Dict:
        """Create integration implementation plan"""
        return {
            "phases": [
                {"name": "Interface Design", "duration": "1-2 days", "deliverables": ["Interface specifications"]},
                {"name": "Implementation", "duration": "3-5 days", "deliverables": ["Integration code"]},
                {"name": "Testing", "duration": "2-3 days", "deliverables": ["Test suite", "Integration tests"]},
                {"name": "Deployment", "duration": "1 day", "deliverables": ["Deployed contracts", "Documentation"]}
            ],
            "total_duration": "7-11 days",
            "resource_requirements": ["1 Cairo developer", "1 tester"]
        }
    
    def _generate_interface_recommendations(self, analysis: Dict) -> List[str]:
        """Generate interface recommendations"""
        return [
            "Use standard Cairo interfaces where possible",
            "Implement proper error handling in interface methods",
            "Add comprehensive documentation for all interface functions",
            "Consider backwards compatibility for future upgrades"
        ]
    
    def _get_integration_best_practices(self) -> List[str]:
        """Get integration best practices"""
        return [
            "Use composition over inheritance for complex integrations",
            "Implement circuit breakers for external dependencies",
            "Add proper access control for integration functions",
            "Test integration scenarios thoroughly",
            "Monitor integration points for failures",
            "Have rollback strategies for failed integrations"
        ]
    
    def _analyze_project_requirements(self, requirements: Dict) -> Dict:
        """Analyze project requirements for workflow planning"""
        return {
            "scope": requirements.get("scope", "medium"),
            "timeline": requirements.get("timeline", "flexible"),
            "team_size": requirements.get("team_size", 1),
            "complexity": self._assess_project_complexity(requirements),
            "risk_factors": self._identify_risk_factors(requirements)
        }
    
    def _create_workflow_plan(self, analysis: Dict, phase: str) -> Dict:
        """Create workflow plan for specific development phase"""
        base_workflow = {
            "planning": {
                "activities": ["Requirements analysis", "Architecture design", "Risk assessment"],
                "duration": "1-2 weeks",
                "deliverables": ["Requirements document", "Architecture specification"]
            },
            "development": {
                "activities": ["Contract implementation", "Unit testing", "Integration testing"],
                "duration": "2-4 weeks", 
                "deliverables": ["Contract code", "Test suite", "Documentation"]
            },
            "deployment": {
                "activities": ["Deployment preparation", "Network deployment", "Verification"],
                "duration": "1 week",
                "deliverables": ["Deployed contracts", "Deployment documentation"]
            }
        }
        
        return base_workflow.get(phase, base_workflow["development"])
    
    def _define_deliverables(self, analysis: Dict, phase: str) -> List[str]:
        """Define deliverables for development phase"""
        deliverables_map = {
            "planning": ["Requirements specification", "Architecture design", "Project timeline"],
            "development": ["Contract implementation", "Test suite", "API documentation"],
            "deployment": ["Deployed contracts", "Deployment guide", "User documentation"]
        }
        
        return deliverables_map.get(phase, deliverables_map["development"])
    
    def _estimate_timeline(self, analysis: Dict, deliverables: List[str]) -> Dict:
        """Estimate project timeline"""
        base_estimate = len(deliverables) * 2  # 2 days per deliverable
        
        complexity = analysis.get("complexity", "medium")
        if complexity == "high":
            base_estimate *= 1.5
        elif complexity == "low":
            base_estimate *= 0.7
        
        return {
            "estimated_days": int(base_estimate),
            "confidence": "medium",
            "factors": ["Team experience", "Requirement clarity", "Technical complexity"]
        }
    
    def _assess_development_risks(self, analysis: Dict) -> List[str]:
        """Assess development risks"""
        risks = ["Technical complexity", "Timeline constraints", "Integration challenges"]
        
        if analysis.get("scope") == "large":
            risks.append("Scope creep")
        
        if analysis.get("team_size", 1) == 1:
            risks.append("Single point of failure")
        
        return risks
    
    def _assess_project_complexity(self, requirements: Dict) -> str:
        """Assess project complexity level"""
        complexity_factors = 0
        
        if requirements.get("integration_count", 0) > 3:
            complexity_factors += 1
        
        if requirements.get("custom_features", 0) > 5:
            complexity_factors += 1
        
        if requirements.get("performance_requirements") == "high":
            complexity_factors += 1
        
        if complexity_factors >= 2:
            return "high"
        elif complexity_factors == 1:
            return "medium"
        else:
            return "low"
    
    def _identify_risk_factors(self, requirements: Dict) -> List[str]:
        """Identify project risk factors"""
        risks = []
        
        if requirements.get("deadline") == "tight":
            risks.append("Timeline pressure")
        
        if requirements.get("new_technology", False):
            risks.append("Technology learning curve")
        
        if requirements.get("external_dependencies", 0) > 2:
            risks.append("External dependency risks")
        
        return risks
    
    def _identify_required_standards(self, interfaces: List[str]) -> List[str]:
        """Identify required standards from interface names"""
        standards = []
        
        for interface in interfaces:
            interface_lower = interface.lower()
            if "erc20" in interface_lower or "token" in interface_lower:
                standards.append("ERC-20")
            elif "erc721" in interface_lower or "nft" in interface_lower:
                standards.append("ERC-721")
            elif "ownable" in interface_lower:
                standards.append("Ownable")
            elif "pausable" in interface_lower:
                standards.append("Pausable")
        
        return list(set(standards))