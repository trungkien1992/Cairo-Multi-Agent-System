#!/usr/bin/env python3
"""
Basic Security Audit Example
============================

This example demonstrates how to use the Cairo Multi-Agent System
to perform a security audit on Cairo smart contracts.
"""

import asyncio
from pathlib import Path

# Import Cairo MAS components
from cairo_mas import start_cairo_umas, cairo_security_audit


async def basic_security_audit_example():
    """
    Example: Basic security audit of Cairo contracts
    """
    print("🔒 Basic Security Audit Example")
    print("=" * 40)
    
    # Step 1: Start the UMAS system with Cairo agents
    print("📡 Starting UMAS system...")
    integration = await start_cairo_umas()
    print("✅ UMAS system ready with specialized Cairo agents")
    
    # Step 2: Define contracts to audit
    # Replace these with your actual contract paths
    contracts = [
        "path/to/your/contract.cairo",
        "path/to/another/contract.cairo"
    ]
    
    # For demonstration, let's create a simple contract file
    demo_contract = Path("demo_contract.cairo")
    demo_contract.write_text("""
#[starknet::contract]
mod DemoContract {
    use starknet::{ContractAddress, get_caller_address};
    
    #[storage]
    struct Storage {
        owner: ContractAddress,
        balance: u256,
    }
    
    #[constructor]
    fn constructor(ref self: ContractState, owner: ContractAddress) {
        self.owner.write(owner);
    }
    
    #[abi(embed_v0)]
    impl ExternalImpl of IExternal<ContractState> {
        fn transfer(ref self: ContractState, amount: u256) {
            // This function lacks access control!
            let current_balance = self.balance.read();
            self.balance.write(current_balance + amount);
        }
        
        fn get_balance(self: @ContractState) -> u256 {
            self.balance.read()
        }
    }
}
""")
    
    contracts = [str(demo_contract)]
    
    # Step 3: Run comprehensive security audit
    print(f"🔍 Auditing {len(contracts)} contracts...")
    
    audit_result = await cairo_security_audit(
        contracts=contracts,
        audit_type='comprehensive'
    )
    
    # Step 4: Display results
    print("\\n📊 SECURITY AUDIT RESULTS")
    print("=" * 30)
    
    print(f"✅ Status: {audit_result.get('status', 'completed')}")
    print(f"🎯 Risk Score: {audit_result.get('risk_score', 0)}/100")
    print(f"📁 Contracts Analyzed: {audit_result.get('contracts_analyzed', 0)}")
    
    # Show vulnerabilities
    vulnerabilities = audit_result.get('vulnerabilities', [])
    print(f"\\n🚨 VULNERABILITIES FOUND: {len(vulnerabilities)}")
    
    if vulnerabilities:
        for i, vuln in enumerate(vulnerabilities, 1):
            severity = vuln.get('severity', 'unknown')
            vuln_type = vuln.get('type', 'unknown')
            line = vuln.get('line', 'unknown')
            description = vuln.get('description', 'No description')
            
            severity_emoji = {'high': '🔴', 'medium': '🟡', 'low': '🔵'}.get(severity, '⚪')
            
            print(f"\\n{i}. {severity_emoji} {vuln_type.replace('_', ' ').title()}")
            print(f"   📍 Line {line}")
            print(f"   📝 {description}")
            
            if 'recommendation' in vuln:
                print(f"   💡 {vuln['recommendation']}")
    else:
        print("   ✅ No vulnerabilities detected")
    
    # Show analysis details
    analysis_details = audit_result.get('analysis_details', {})
    if analysis_details:
        print(f"\\n📋 CONTRACT ANALYSIS:")
        for contract_name, details in analysis_details.items():
            metrics = details.get('metrics', {})
            contract_vulns = len(details.get('vulnerabilities', []))
            
            print(f"   📄 {contract_name}:")
            print(f"      • Lines of code: {metrics.get('lines_of_code', 'unknown')}")
            print(f"      • Issues found: {contract_vulns}")
    
    # Cleanup demo file
    demo_contract.unlink()
    
    print("\\n✅ Security audit completed!")
    print("🎯 The Cairo Multi-Agent System provided real code analysis")


async def main():
    """Main function to run the example"""
    try:
        await basic_security_audit_example()
    except Exception as e:
        print(f"❌ Error: {e}")
        print("💡 Make sure you have Redis running and all dependencies installed")


if __name__ == "__main__":
    asyncio.run(main())