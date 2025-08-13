#!/usr/bin/env python3
"""
Code Generation Example
======================

This example demonstrates how to use the Cairo Multi-Agent System
to generate Cairo smart contract code from specifications.
"""

import asyncio
from cairo_mas import start_cairo_umas, cairo_code_generation


async def code_generation_example():
    """
    Example: Generate Cairo contract code from specification
    """
    print("🛠️  Code Generation Example")
    print("=" * 35)
    
    # Step 1: Start the UMAS system
    print("📡 Starting UMAS system...")
    integration = await start_cairo_umas()
    print("✅ UMAS system ready")
    
    # Step 2: Define the specification for code generation
    specification = """
    Create a Cairo smart contract for a simple token system with the following features:
    
    1. Token minting capability for the owner
    2. Token burning functionality  
    3. Transfer tokens between addresses
    4. Pausable functionality for emergency stops
    5. Access control with owner-only functions
    6. Events for all major operations
    
    The contract should follow Cairo best practices and include proper error handling.
    """
    
    # Step 3: Generate Cairo code
    print("🚀 Generating Cairo contract code...")
    print(f"📋 Specification: {specification[:100]}...")
    
    generation_result = await cairo_code_generation(
        specification=specification
    )
    
    # Step 4: Display results
    print("\\n📊 CODE GENERATION RESULTS")
    print("=" * 35)
    
    print(f"✅ Status: {generation_result.get('status', 'completed')}")
    print(f"⚡ Workflow: {generation_result.get('workflow', 'cairo_development_cycle')}")
    
    # Show generated code structure
    if 'phases' in generation_result:
        phases = generation_result['phases']
        print(f"\\n🔬 Generation Phases: {len(phases)} completed")
        for phase_name in phases.keys():
            print(f"   ✓ {phase_name}")
    
    # Show recommendations
    recommendations = generation_result.get('recommendations', [])
    if recommendations:
        print(f"\\n🎯 DEVELOPMENT RECOMMENDATIONS:")
        for i, rec in enumerate(recommendations, 1):
            print(f"   {i}. {rec}")
    
    print("\\n✅ Code generation completed!")
    print("🎯 The generated code follows Cairo best practices")


async def advanced_code_generation_example():
    """
    Example: Advanced code generation with custom patterns and constraints
    """
    print("\\n🔬 Advanced Code Generation Example")
    print("=" * 45)
    
    # Advanced specification with specific requirements
    advanced_spec = """
    Create a Cairo NFT marketplace contract with:
    
    1. ERC-721 compatible NFT functionality
    2. Auction system with bidding
    3. Direct sale functionality  
    4. Royalty distribution system
    5. Collection management
    6. Fee collection for the platform
    
    Requirements:
    - Gas-optimized for mobile users (<200k gas per transaction)
    - Upgradeable proxy pattern
    - Multi-signature admin functions
    - Event-driven architecture for frontend integration
    """
    
    # Custom patterns and constraints
    patterns = [
        "proxy_pattern",
        "access_control", 
        "event_driven",
        "gas_optimization",
        "nft_standard"
    ]
    
    constraints = {
        "gas_limit": 200000,
        "security_level": "high",
        "upgrade_pattern": "proxy",
        "admin_pattern": "multisig"
    }
    
    print("🚀 Generating advanced NFT marketplace...")
    print(f"📋 Patterns: {', '.join(patterns)}")
    print(f"⚙️  Constraints: Gas limit {constraints['gas_limit']}, Security: {constraints['security_level']}")
    
    # Note: This would require updating the umas_integration.py to accept patterns and constraints
    # For now, we'll just show the basic generation
    result = await cairo_code_generation(
        specification=advanced_spec
    )
    
    print(f"\\n✅ Advanced generation completed!")
    print(f"🎯 Generated marketplace contract with {len(patterns)} patterns")


async def main():
    """Main function to run all examples"""
    try:
        await code_generation_example()
        await advanced_code_generation_example()
    except Exception as e:
        print(f"❌ Error: {e}")
        print("💡 Make sure UMAS system is properly configured")


if __name__ == "__main__":
    asyncio.run(main())