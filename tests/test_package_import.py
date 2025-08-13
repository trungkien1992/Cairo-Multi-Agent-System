#!/usr/bin/env python3
"""
Package Import Test
==================

Test that all Cairo Multi-Agent System components can be imported successfully.
"""

import pytest
import sys
from pathlib import Path

# Add the package to path
package_root = Path(__file__).parent.parent
sys.path.insert(0, str(package_root))


def test_core_imports():
    """Test that core components can be imported"""
    try:
        import cairo_mas
        assert hasattr(cairo_mas, '__version__')
        print(f"✅ Main package imported: cairo_mas v{cairo_mas.__version__}")
    except ImportError as e:
        pytest.fail(f"Failed to import cairo_mas: {e}")


def test_agent_imports():
    """Test that agents can be imported"""
    try:
        from cairo_mas.agents import CairoSecurityAgent, CairoDevelopmentAgent
        print("✅ Agents imported: CairoSecurityAgent, CairoDevelopmentAgent")
    except ImportError as e:
        pytest.fail(f"Failed to import agents: {e}")


def test_workflow_imports():
    """Test that workflows can be imported"""
    try:
        from cairo_mas.workflows import get_cairo_workflow_templates
        print("✅ Workflows imported: get_cairo_workflow_templates")
    except ImportError as e:
        pytest.fail(f"Failed to import workflows: {e}")


def test_core_system_imports():
    """Test that core UMAS components can be imported"""
    try:
        from cairo_mas.core import UltimateMultiAgentSystem, UltimateAgent
        print("✅ Core system imported: UltimateMultiAgentSystem, UltimateAgent")
    except ImportError as e:
        pytest.fail(f"Failed to import core system: {e}")


def test_integration_functions():
    """Test that integration functions can be imported"""
    try:
        from cairo_mas import (
            start_cairo_umas,
            cairo_security_audit,
            cairo_code_generation,
            get_cairo_umas_status
        )
        print("✅ Integration functions imported")
    except ImportError as e:
        pytest.fail(f"Failed to import integration functions: {e}")


def test_agent_instantiation():
    """Test that agents can be instantiated without UMAS dependencies"""
    try:
        from cairo_mas.agents import CairoSecurityAgent, CairoDevelopmentAgent
        
        # These should work even without full UMAS setup
        security_agent = CairoSecurityAgent()
        dev_agent = CairoDevelopmentAgent()
        
        assert security_agent is not None
        assert dev_agent is not None
        print("✅ Agents can be instantiated")
    except Exception as e:
        pytest.fail(f"Failed to instantiate agents: {e}")


def test_workflow_template_creation():
    """Test that workflow templates can be created"""
    try:
        from cairo_mas.workflows import CairoWorkflowTemplates
        
        templates = CairoWorkflowTemplates()
        assert hasattr(templates, 'templates')
        assert len(templates.templates) > 0
        print(f"✅ Workflow templates created: {len(templates.templates)} templates")
    except Exception as e:
        pytest.fail(f"Failed to create workflow templates: {e}")


if __name__ == "__main__":
    """Run all tests when executed directly"""
    print("🧪 Cairo Multi-Agent System Package Import Tests")
    print("=" * 55)
    
    tests = [
        test_core_imports,
        test_agent_imports,
        test_workflow_imports,
        test_core_system_imports,
        test_integration_functions,
        test_agent_instantiation,
        test_workflow_template_creation
    ]
    
    passed = 0
    failed = 0
    
    for test in tests:
        try:
            test()
            passed += 1
        except Exception as e:
            print(f"❌ {test.__name__}: {e}")
            failed += 1
    
    print(f"\n📊 Test Results: {passed} passed, {failed} failed")
    
    if failed == 0:
        print("🎉 All import tests passed! Package is ready to use.")
    else:
        print("⚠️  Some tests failed. Check dependencies and package structure.")
    
    exit(0 if failed == 0 else 1)