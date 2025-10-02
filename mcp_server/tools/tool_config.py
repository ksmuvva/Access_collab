"""
Tool Configuration and Capabilities Reference
Complete guide to all accessibility testing tools integrated in the platform
"""

from typing import Dict, List, Any

# ============================================================================
# TOOL CAPABILITIES MATRIX
# ============================================================================

TOOL_CAPABILITIES = {
    "axe-core": {
        "name": "axe DevTools (Deque)",
        "type": "automated",
        "purpose": "Industry-standard accessibility testing engine",
        "strengths": [
            "90+ accessibility rules",
            "Fast and accurate",
            "Zero false positives",
            "WCAG 2.0, 2.1, 2.2 compliant",
            "Section 508 support"
        ],
        "coverage": {
            "wcag_2.2": True,
            "section_508": True,
            "aria": True,
            "color_contrast": True,
            "keyboard": True,
            "screen_reader": True
        },
        "output": "JSON with detailed violation data",
        "requires": "Browser integration",
        "cost": "Free (open source)",
        "best_for": "Automated CI/CD integration, real-time testing",
        "limitations": "Cannot detect all issues (estimated 57% automated coverage)"
    },
    
    "wave": {
        "name": "WAVE (WebAIM)",
        "type": "automated + visual",
        "purpose": "Visual accessibility evaluation with detailed feedback",
        "strengths": [
            "Visual representation of issues",
            "Identifies errors, alerts, and features",
            "Contrast analysis",
            "Structural analysis",
            "Educational feedback"
        ],
        "coverage": {
            "wcag_2.2": True,
            "section_508": True,
            "aria": True,
            "color_contrast": True,
            "keyboard": True,
            "screen_reader": True
        },
        "output": "JSON with visual mapping data",
        "requires": "API key (free tier available)",
        "cost": "Free tier, paid for high volume",
        "best_for": "Learning accessibility, visual issue identification",
        "limitations": "API rate limits, URL-only scanning"
    },
    
    "lighthouse": {
        "name": "Lighthouse (Google)",
        "type": "automated audit",
        "purpose": "Comprehensive web quality auditing",
        "strengths": [
            "Performance + accessibility combined",
            "Chrome DevTools integration",
            "Scoring system (0-100)",
            "Best practices audits",
            "PWA compliance",
            "SEO analysis"
        ],
        "coverage": {
            "wcag_2.2": True,
            "section_508": False,
            "aria": True,
            "color_contrast": True,
            "keyboard": True,
            "screen_reader": True
        },
        "output": "JSON with scores and metrics",
        "requires": "Node.js, Chrome/Chromium",
        "cost": "Free (open source)",
        "best_for": "Overall site quality, performance correlation",
        "limitations": "Limited to Chrome, slower than other tools"
    },
    
    "pa11y": {
        "name": "Pa11y",
        "type": "automated CLI",
        "purpose": "Command-line accessibility testing",
        "strengths": [
            "CI/CD friendly",
            "Multiple standard support",
            "HTML CodeSniffer integration",
            "Threshold-based testing",
            "Dashboard available (pa11y-dashboard)"
        ],
        "coverage": {
            "wcag_2.2": True,
            "section_508": False,
            "aria": True,
            "color_contrast": True,
            "keyboard": True,
            "screen_reader": True
        },
        "output": "JSON with issue categorization",
        "requires": "Node.js",
        "cost": "Free (open source)",
        "best_for": "Continuous integration, automated testing pipelines",
        "limitations": "Command-line only, requires Node.js"
    },
    
    "accessibility_insights": {
        "name": "Accessibility Insights (Microsoft)",
        "type": "automated + assisted + manual",
        "purpose": "Enterprise-grade accessibility testing suite",
        "strengths": [
            "Three testing modes (automated, assisted, manual)",
            "Guided manual testing",
            "Assessment workflow",
            "Enterprise reporting",
            "axe-core powered",
            "Section 508 compliance"
        ],
        "coverage": {
            "wcag_2.2": True,
            "section_508": True,
            "aria": True,
            "color_contrast": True,
            "keyboard": True,
            "screen_reader": True
        },
        "output": "Comprehensive JSON with manual test guides",
        "requires": "Browser integration",
        "cost": "Free (open source)",
        "best_for": "Enterprise compliance, comprehensive audits",
        "limitations": "More complex setup, requires manual testing for full coverage"
    }
}


# ============================================================================
# WCAG 2.2 COVERAGE BY TOOL
# ============================================================================

WCAG_COVERAGE = {
    "perceivable": {
        "1.1_text_alternatives": {
            "axe-core": True,
            "wave": True,
            "lighthouse": True,
            "pa11y": True,
            "accessibility_insights": True
        },
        "1.3_adaptable": {
            "axe-core": True,
            "wave": True,
            "lighthouse": True,
            "pa11y": True,
            "accessibility_insights": True
        },
        "1.4_distinguishable": {
            "axe-core": True,
            "wave": True,
            "lighthouse": True,
            "pa11y": True,
            "accessibility_insights": True
        }
    },
    "operable": {
        "2.1_keyboard_accessible": {
            "axe-core": True,
            "wave": True,
            "lighthouse": True,
            "pa11y": True,
            "accessibility_insights": True
        },
        "2.4_navigable": {
            "axe-core": True,
            "wave": True,
            "lighthouse": True,
            "pa11y": True,
            "accessibility_insights": True
        },
        "2.5_input_modalities": {
            "axe-core": True,
            "wave": True,
            "lighthouse": False,
            "pa11y": True,
            "accessibility_insights": True
        }
    },
    "understandable": {
        "3.1_readable": {
            "axe-core": True,
            "wave": True,
            "lighthouse": True,
            "pa11y": True,
            "accessibility_insights": True
        },
        "3.2_predictable": {
            "axe-core": True,
            "wave": True,
            "lighthouse": False,
            "pa11y": True,
            "accessibility_insights": True
        },
        "3.3_input_assistance": {
            "axe-core": True,
            "wave": True,
            "lighthouse": True,
            "pa11y": True,
            "accessibility_insights": True
        }
    },
    "robust": {
        "4.1_compatible": {
            "axe-core": True,
            "wave": True,
            "lighthouse": True,
            "pa11y": True,
            "accessibility_insights": True
        }
    }
}


# ============================================================================
# TOOL SELECTION GUIDE
# ============================================================================

TOOL_SELECTION_GUIDE = {
    "quick_scan": ["axe-core"],
    "comprehensive_audit": ["wave", "lighthouse", "accessibility_insights"],
    "ci_cd_integration": ["axe-core", "pa11y"],
    "learning_accessibility": ["wave", "accessibility_insights"],
    "performance_correlation": ["lighthouse"],
    "enterprise_compliance": ["accessibility_insights", "wave"],
    "visual_feedback": ["wave"],
    "manual_testing_guidance": ["accessibility_insights"]
}


# ============================================================================
# INSTALLATION REQUIREMENTS
# ============================================================================

INSTALLATION_REQUIREMENTS = {
    "axe-core": {
        "runtime": "Browser (via Playwright)",
        "install_command": None,  # Loaded from CDN
        "dependencies": ["playwright"]
    },
    "wave": {
        "runtime": "API (HTTP)",
        "install_command": None,
        "dependencies": ["aiohttp"],
        "api_key_required": True,
        "api_key_url": "https://wave.webaim.org/api/"
    },
    "lighthouse": {
        "runtime": "Node.js CLI",
        "install_command": "npm install -g lighthouse",
        "dependencies": ["Node.js", "Chrome/Chromium"]
    },
    "pa11y": {
        "runtime": "Node.js CLI",
        "install_command": "npm install -g pa11y",
        "dependencies": ["Node.js"]
    },
    "accessibility_insights": {
        "runtime": "Browser (via axe-core)",
        "install_command": None,
        "dependencies": ["playwright", "axe-core"]
    }
}


# ============================================================================
# RECOMMENDED TESTING STRATEGY
# ============================================================================

TESTING_STRATEGY = {
    "phase_1_automated": {
        "tools": ["axe-core", "lighthouse"],
        "purpose": "Catch obvious violations quickly",
        "frequency": "Every commit/build"
    },
    "phase_2_comprehensive": {
        "tools": ["wave", "pa11y"],
        "purpose": "Detailed analysis and documentation",
        "frequency": "Weekly or before releases"
    },
    "phase_3_assisted": {
        "tools": ["accessibility_insights"],
        "purpose": "Guided manual testing",
        "frequency": "Monthly or for major features"
    },
    "phase_4_manual": {
        "tools": ["screen readers", "keyboard testing"],
        "purpose": "Real user experience validation",
        "frequency": "Before major releases"
    }
}


# ============================================================================
# HELPER FUNCTIONS
# ============================================================================

def get_tool_info(tool_name: str) -> Dict[str, Any]:
    """Get detailed information about a specific tool"""
    return TOOL_CAPABILITIES.get(tool_name.lower().replace("-", "_"), {})


def get_recommended_tools(use_case: str) -> List[str]:
    """Get recommended tools for a specific use case"""
    return TOOL_SELECTION_GUIDE.get(use_case, [])


def get_installation_info(tool_name: str) -> Dict[str, Any]:
    """Get installation requirements for a tool"""
    return INSTALLATION_REQUIREMENTS.get(tool_name.lower().replace("-", "_"), {})


def get_all_tools() -> List[str]:
    """Get list of all available tools"""
    return list(TOOL_CAPABILITIES.keys())


def compare_tools(tool1: str, tool2: str) -> Dict[str, Any]:
    """Compare two tools side by side"""
    t1 = get_tool_info(tool1)
    t2 = get_tool_info(tool2)
    
    return {
        "tool1": {
            "name": t1.get("name", ""),
            "type": t1.get("type", ""),
            "best_for": t1.get("best_for", ""),
            "cost": t1.get("cost", "")
        },
        "tool2": {
            "name": t2.get("name", ""),
            "type": t2.get("type", ""),
            "best_for": t2.get("best_for", ""),
            "cost": t2.get("cost", "")
        }
    }


# ============================================================================
# TOOL CAPABILITIES SUMMARY
# ============================================================================

def print_tool_summary():
    """Print summary of all tools"""
    print("\n" + "="*80)
    print("ACCESSIBILITY TESTING TOOLS - COMPREHENSIVE GUIDE")
    print("="*80 + "\n")
    
    for tool_id, info in TOOL_CAPABILITIES.items():
        print(f"📊 {info['name']}")
        print(f"   Type: {info['type']}")
        print(f"   Purpose: {info['purpose']}")
        print(f"   Best For: {info['best_for']}")
        print(f"   Cost: {info['cost']}")
        print(f"   WCAG 2.2: {'✅' if info['coverage']['wcag_2.2'] else '❌'}")
        print()


if __name__ == "__main__":
    print_tool_summary()
