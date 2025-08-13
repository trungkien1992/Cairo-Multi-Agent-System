#!/usr/bin/env python3
"""
Full Workflow Example
====================

This example demonstrates a complete Cairo development workflow using
the Cairo Multi-Agent System, from initial specification to final deployment.
"""

import asyncio
from pathlib import Path
from cairo_mas import (
    start_cairo_umas, 
    cairo_security_audit, 
    cairo_code_generation,
    get_cairo_workflow_templates
)


async def full_development_workflow():
    """
    Complete development workflow: Specification → Generation → Audit → Review
    """
    print("🚀 COMPLETE CAIRO DEVELOPMENT WORKFLOW")
    print("=" * 50)
    
    # Step 1: Initialize UMAS system
    print("📡 Step 1: Initializing Cairo Multi-Agent System...")
    integration = await start_cairo_umas()
    workflows = get_cairo_workflow_templates()
    
    print("✅ System ready with:")
    print(f"   • {len(integration.system.agents)} specialized agents")
    print(f"   • {len(workflows.templates)} workflow templates")
    print()
    
    # Step 2: Project Specification
    project_spec = """
    Smart Contract Project: Decentralized Voting System
    
    Requirements:
    1. Voters can register with their address
    2. Admin can create proposals with voting periods
    3. Registered voters can vote on active proposals
    4. Each voter can only vote once per proposal
    5. Voting results are publicly viewable
    6. Time-bound voting periods
    7. Emergency pause functionality
    8. Vote delegation system
    
    Security Requirements:
    - Prevent double voting
    - Protect against vote manipulation
    - Access control for admin functions
    - Audit trail for all votes
    
    Performance Requirements:
    - Gas-efficient voting operations
    - Scalable to 10,000+ voters
    - Quick result calculation
    """
    
    print("📋 Step 2: Project Specification")
    print("=" * 35)
    print("Project: Decentralized Voting System")
    print("Features: Registration, Proposals, Voting, Delegation")
    print("Security: Anti-double voting, Access control, Audit trail")
    print()
    
    # Step 3: Code Generation
    print("🛠️  Step 3: AI-Powered Code Generation")
    print("=" * 40)
    
    generation_result = await cairo_code_generation(specification=project_spec)
    
    print(f"✅ Code generation completed")
    print(f"⚡ Workflow: {generation_result.get('workflow', 'cairo_development_cycle')}")
    
    # Create a demo contract file for security analysis
    demo_voting_contract = Path("voting_contract.cairo")
    demo_voting_contract.write_text("""
#[starknet::contract]
mod VotingContract {
    use starknet::{ContractAddress, get_caller_address, get_block_timestamp};
    
    #[storage]
    struct Storage {
        admin: ContractAddress,
        proposal_count: u32,
        proposals: Map<u32, Proposal>,
        votes: Map<(u32, ContractAddress), bool>,
        voters: Map<ContractAddress, bool>,
        is_paused: bool,
    }
    
    #[derive(Drop, Serde, starknet::Store)]
    struct Proposal {
        id: u32,
        title: felt252,
        description: felt252,
        start_time: u64,
        end_time: u64,
        yes_votes: u32,
        no_votes: u32,
        active: bool,
    }
    
    #[event]
    #[derive(Drop, starknet::Event)]
    enum Event {
        ProposalCreated: ProposalCreated,
        VoteCast: VoteCast,
        VoterRegistered: VoterRegistered,
    }
    
    #[derive(Drop, starknet::Event)]
    struct ProposalCreated {
        #[key]
        proposal_id: u32,
        title: felt252,
    }
    
    #[derive(Drop, starknet::Event)]
    struct VoteCast {
        #[key]
        voter: ContractAddress,
        #[key]
        proposal_id: u32,
        vote: bool,
    }
    
    #[derive(Drop, starknet::Event)]
    struct VoterRegistered {
        #[key]
        voter: ContractAddress,
    }
    
    #[constructor]
    fn constructor(ref self: ContractState, admin: ContractAddress) {
        self.admin.write(admin);
        self.proposal_count.write(0);
        self.is_paused.write(false);
    }
    
    #[abi(embed_v0)]
    impl VotingImpl of IVoting<ContractState> {
        fn register_voter(ref self: ContractState) {
            self._assert_not_paused();
            let caller = get_caller_address();
            self.voters.write(caller, true);
            self.emit(VoterRegistered { voter: caller });
        }
        
        fn create_proposal(
            ref self: ContractState, 
            title: felt252, 
            description: felt252,
            duration: u64
        ) {
            self._assert_only_admin();
            self._assert_not_paused();
            
            let proposal_id = self.proposal_count.read() + 1;
            let current_time = get_block_timestamp();
            
            let proposal = Proposal {
                id: proposal_id,
                title,
                description,
                start_time: current_time,
                end_time: current_time + duration,
                yes_votes: 0,
                no_votes: 0,
                active: true,
            };
            
            self.proposals.write(proposal_id, proposal);
            self.proposal_count.write(proposal_id);
            
            self.emit(ProposalCreated { proposal_id, title });
        }
        
        fn vote(ref self: ContractState, proposal_id: u32, vote: bool) {
            self._assert_not_paused();
            let caller = get_caller_address();
            
            // Check voter is registered
            assert(self.voters.read(caller), 'Voter not registered');
            
            // Check hasn't voted before
            assert(!self.votes.read((proposal_id, caller)), 'Already voted');
            
            // Check proposal exists and is active
            let mut proposal = self.proposals.read(proposal_id);
            assert(proposal.active, 'Proposal not active');
            
            // Check voting period
            let current_time = get_block_timestamp();
            assert(current_time >= proposal.start_time, 'Voting not started');
            assert(current_time <= proposal.end_time, 'Voting ended');
            
            // Record vote
            self.votes.write((proposal_id, caller), true);
            
            // Update vote count - POTENTIAL ISSUE: No overflow protection
            if vote {
                proposal.yes_votes = proposal.yes_votes + 1;
            } else {
                proposal.no_votes = proposal.no_votes + 1;
            }
            
            self.proposals.write(proposal_id, proposal);
            self.emit(VoteCast { voter: caller, proposal_id, vote });
        }
        
        fn get_proposal(self: @ContractState, proposal_id: u32) -> Proposal {
            self.proposals.read(proposal_id)
        }
        
        fn pause(ref self: ContractState) {
            // SECURITY ISSUE: Missing access control!
            self.is_paused.write(true);
        }
    }
    
    #[generate_trait]
    impl InternalImpl of InternalTrait {
        fn _assert_only_admin(self: @ContractState) {
            let caller = get_caller_address();
            assert(caller == self.admin.read(), 'Only admin');
        }
        
        fn _assert_not_paused(self: @ContractState) {
            assert(!self.is_paused.read(), 'Contract paused');
        }
    }
}
""")
    
    print()
    
    # Step 4: Security Audit
    print("🔒 Step 4: Comprehensive Security Audit")
    print("=" * 40)
    
    audit_result = await cairo_security_audit(
        contracts=[str(demo_voting_contract)],
        audit_type='comprehensive'
    )
    
    print(f"✅ Security audit completed")
    print(f"🎯 Risk Score: {audit_result.get('risk_score', 0)}/100")
    
    vulnerabilities = audit_result.get('vulnerabilities', [])
    print(f"🚨 Vulnerabilities Found: {len(vulnerabilities)}")
    
    if vulnerabilities:
        print("\\nTop Security Issues:")
        for i, vuln in enumerate(vulnerabilities[:3], 1):
            severity = vuln.get('severity', 'unknown')
            vuln_type = vuln.get('type', 'unknown')
            line = vuln.get('line', 'unknown')
            
            severity_emoji = {'high': '🔴', 'medium': '🟡', 'low': '🔵'}.get(severity, '⚪')
            print(f"   {i}. {severity_emoji} {vuln_type.replace('_', ' ').title()} (Line {line})")
    
    print()
    
    # Step 5: Expert Coordination
    print("🤝 Step 5: Multi-Expert Coordination")
    print("=" * 38)
    
    expert_query = """
    Based on the security audit results, what are the priority fixes needed 
    for this voting contract before deployment? Consider:
    1. Critical security vulnerabilities
    2. Gas optimization opportunities  
    3. Code quality improvements
    4. Testing strategy recommendations
    """
    
    coordination_result = await workflows.templates['cairo_expert_coordination'](
        integration.system,
        {
            'query': expert_query,
            'mode': 'collaborative',
            'contracts': [str(demo_voting_contract)]
        }
    )
    
    print(f"✅ Expert coordination completed")
    print(f"⚡ Workflow: {coordination_result.get('workflow', 'cairo_expert_coordination')}")
    
    # Show expert recommendations
    recommendations = coordination_result.get('recommendations', [])
    if recommendations:
        print("\\n🎯 Expert Recommendations:")
        for i, rec in enumerate(recommendations[:4], 1):
            print(f"   {i}. {rec}")
    
    print()
    
    # Step 6: Comprehensive Review
    print("🔍 Step 6: Final Code Review")
    print("=" * 32)
    
    review_result = await workflows.templates['cairo_comprehensive_review'](
        integration.system,
        {
            'contracts': [str(demo_voting_contract)],
            'review_scope': 'comprehensive',
            'focus_areas': ['security', 'gas_optimization', 'code_quality']
        }
    )
    
    print(f"✅ Comprehensive review completed")
    print(f"⚡ Workflow: {review_result.get('workflow', 'cairo_comprehensive_review')}")
    
    print()
    
    # Step 7: Deployment Readiness Assessment
    print("🚀 Step 7: Deployment Readiness Assessment")
    print("=" * 45)
    
    # Calculate readiness score
    risk_score = audit_result.get('risk_score', 0)
    vuln_count = len(vulnerabilities)
    
    if risk_score < 20 and vuln_count < 3:
        readiness = "READY"
        readiness_emoji = "✅"
    elif risk_score < 50 and vuln_count < 5:
        readiness = "NEEDS REVIEW"
        readiness_emoji = "⚠️"
    else:
        readiness = "NOT READY"
        readiness_emoji = "❌"
    
    print(f"{readiness_emoji} Deployment Status: {readiness}")
    print(f"📊 Risk Assessment: {risk_score}/100 risk score, {vuln_count} vulnerabilities")
    
    if readiness == "READY":
        print("🎉 Contract is ready for deployment!")
        print("✅ All security checks passed")
        print("✅ Code quality standards met")
        print("✅ Expert review completed")
    else:
        print("🔧 Required actions before deployment:")
        print("   1. Address security vulnerabilities")
        print("   2. Implement expert recommendations")
        print("   3. Run additional testing")
        print("   4. Perform final security review")
    
    # Cleanup
    demo_voting_contract.unlink()
    
    print("\\n🎯 WORKFLOW COMPLETED")
    print("=" * 25)
    print("✅ Full development lifecycle demonstrated")
    print("🚀 Cairo Multi-Agent System provided comprehensive support")


async def main():
    """Main function to run the complete workflow"""
    try:
        await full_development_workflow()
    except Exception as e:
        print(f"❌ Error in workflow: {e}")
        print("💡 Ensure all dependencies are installed and Redis is running")


if __name__ == "__main__":
    asyncio.run(main())