"""
Keyboard Accessible Tool
Checks WCAG 2.2 Guidelines 2.1.1, 2.1.2, 2.4.3, 2.4.7 - Keyboard Accessibility
"""

import json
from typing import Optional, Dict, Any, List

from ..utils.browser_helper import scan_with_axe
from ..utils.wcag_guidelines import map_axe_rule_to_wcag


async def scan_keyboard_accessible(
    url: Optional[str] = None,
    html_content: Optional[str] = None,
    level: str = "AA"
) -> Dict[str, Any]:
    """
    Scan for keyboard accessibility issues

    Checks:
    - Keyboard operability (all functions via keyboard)
    - No keyboard traps
    - Logical focus order
    - Visible focus indicators
    - Tab index issues
    - Skip links

    Args:
        url: URL to scan
        html_content: HTML content to scan
        level: WCAG conformance level

    Returns:
        Dictionary with scan results
    """

    # Run axe-core scan
    axe_results = await scan_with_axe(
        url=url,
        html_content=html_content,
        level=level
    )

    # Filter for keyboard accessibility issues
    keyboard_rules = [
        "accesskeys",
        "focus-order-semantics",
        "tabindex",
        "bypass",
        "aria-hidden-focus",
        "scrollable-region-focusable",
    ]

    violations = []
    passes = []

    for violation in axe_results.get("violations", []):
        if violation["id"] in keyboard_rules:
            violations.append(_format_violation(violation))

    for pass_rule in axe_results.get("passes", []):
        if pass_rule["id"] in keyboard_rules:
            passes.append(_format_pass(pass_rule))

    # Calculate statistics
    total_issues = sum(len(v.get("nodes", [])) for v in violations)
    critical_issues = sum(
        len(v.get("nodes", []))
        for v in violations
        if v.get("impact") in ["critical", "serious"]
    )

    result = {
        "tool": "scan_keyboard_accessible",
        "wcag_guidelines": ["2.1.1", "2.1.2", "2.4.3", "2.4.7"],
        "guideline_info": [
            {
                "id": "2.1.1",
                "level": "A",
                "title": "Keyboard",
                "description": "All functionality available from keyboard"
            },
            {
                "id": "2.1.2",
                "level": "A",
                "title": "No Keyboard Trap",
                "description": "Focus can move away from any component"
            },
            {
                "id": "2.4.3",
                "level": "A",
                "title": "Focus Order",
                "description": "Components receive focus in meaningful order"
            },
            {
                "id": "2.4.7",
                "level": "AA",
                "title": "Focus Visible",
                "description": "Keyboard focus indicator is visible"
            }
        ],
        "scan_level": level,
        "url": url or "HTML Content",
        "summary": {
            "total_violations": len(violations),
            "total_issues": total_issues,
            "critical_issues": critical_issues,
            "passed_checks": len(passes)
        },
        "violations": violations,
        "passes": passes,
        "recommendations": _generate_recommendations(violations)
    }

    return result


def _format_violation(violation: Dict) -> Dict[str, Any]:
    """Format axe violation for output"""
    wcag_ids = map_axe_rule_to_wcag(violation["id"])

    return {
        "rule_id": violation["id"],
        "description": violation["description"],
        "help": violation["help"],
        "help_url": violation["helpUrl"],
        "impact": violation["impact"],
        "wcag_guidelines": wcag_ids,
        "node_count": len(violation.get("nodes", [])),
        "nodes": [
            {
                "html": node["html"],
                "target": node["target"],
                "failure_summary": node.get("failureSummary", ""),
                "impact": node.get("impact", "unknown")
            }
            for node in violation.get("nodes", [])
        ]
    }


def _format_pass(pass_rule: Dict) -> Dict[str, Any]:
    """Format axe pass result"""
    return {
        "rule_id": pass_rule["id"],
        "description": pass_rule["description"],
        "node_count": len(pass_rule.get("nodes", []))
    }


def _generate_recommendations(violations: List[Dict]) -> List[str]:
    """Generate actionable recommendations based on violations"""
    recommendations = []

    rule_recommendations = {
        "accesskeys": "Remove or modify conflicting accesskey attributes that may interfere with assistive technology.",
        "focus-order-semantics": "Ensure focusable elements have appropriate semantic roles.",
        "tabindex": "Avoid positive tabindex values. Use tabindex='0' for custom interactive elements, tabindex='-1' to remove from tab order.",
        "bypass": "Add skip links or ARIA landmarks to allow users to bypass repeated content blocks.",
        "aria-hidden-focus": "Ensure focusable elements are not hidden with aria-hidden='true'.",
        "scrollable-region-focusable": "Make scrollable regions keyboard accessible by adding tabindex='0'.",
    }

    seen_rules = set()
    for violation in violations:
        rule_id = violation["rule_id"]
        if rule_id not in seen_rules and rule_id in rule_recommendations:
            recommendations.append(rule_recommendations[rule_id])
            seen_rules.add(rule_id)

    # Add general keyboard accessibility recommendations
    if violations:
        recommendations.append("Test all interactive elements with keyboard only (Tab, Enter, Space, Arrow keys).")
        recommendations.append("Ensure visible focus indicators on all focusable elements (CSS :focus styles).")
    else:
        recommendations.append("No keyboard accessibility issues found. Remember to manually test keyboard navigation!")

    return recommendations
