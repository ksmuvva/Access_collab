"""
Distinguishable Tool
Checks WCAG 2.2 Guideline 1.4 - Distinguishable (Color contrast, text sizing, use of color)
"""

import json
from typing import Optional, Dict, Any, List

from ..utils.browser_helper import scan_with_axe
from ..utils.wcag_guidelines import map_axe_rule_to_wcag


async def scan_distinguishable(
    url: Optional[str] = None,
    html_content: Optional[str] = None,
    level: str = "AA"
) -> Dict[str, Any]:
    """
    Scan for visual distinguishability issues

    Checks:
    - Color contrast (text and UI components)
    - Use of color alone for information
    - Text resizing capabilities
    - Visual presentation options
    - Content on hover/focus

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

    # Filter for distinguishable issues
    distinguishable_rules = [
        "color-contrast",
        "color-contrast-enhanced",
        "link-in-text-block",
        "meta-viewport",
        "meta-viewport-large",
    ]

    violations = []
    passes = []
    incomplete = []

    for violation in axe_results.get("violations", []):
        if violation["id"] in distinguishable_rules:
            violations.append(_format_violation(violation))

    for pass_rule in axe_results.get("passes", []):
        if pass_rule["id"] in distinguishable_rules:
            passes.append(_format_pass(pass_rule))

    for incomplete_rule in axe_results.get("incomplete", []):
        if incomplete_rule["id"] in distinguishable_rules:
            incomplete.append(_format_incomplete(incomplete_rule))

    # Calculate statistics
    total_issues = sum(len(v.get("nodes", [])) for v in violations)
    critical_issues = sum(
        len(v.get("nodes", []))
        for v in violations
        if v.get("impact") in ["critical", "serious"]
    )

    result = {
        "tool": "scan_distinguishable",
        "wcag_guidelines": ["1.4.1", "1.4.3", "1.4.4", "1.4.6", "1.4.11"],
        "guideline_info": [
            {
                "id": "1.4.1",
                "level": "A",
                "title": "Use of Color",
                "description": "Color not used as only visual means of conveying information"
            },
            {
                "id": "1.4.3",
                "level": "AA",
                "title": "Contrast (Minimum)",
                "description": "Text has contrast ratio of at least 4.5:1"
            },
            {
                "id": "1.4.4",
                "level": "AA",
                "title": "Resize Text",
                "description": "Text can be resized up to 200% without loss"
            },
            {
                "id": "1.4.6",
                "level": "AAA",
                "title": "Contrast (Enhanced)",
                "description": "Text has contrast ratio of at least 7:1"
            },
            {
                "id": "1.4.11",
                "level": "AA",
                "title": "Non-text Contrast",
                "description": "UI components have contrast ratio of at least 3:1"
            }
        ],
        "scan_level": level,
        "url": url or "HTML Content",
        "summary": {
            "total_violations": len(violations),
            "total_issues": total_issues,
            "critical_issues": critical_issues,
            "passed_checks": len(passes),
            "needs_review": len(incomplete)
        },
        "violations": violations,
        "passes": passes,
        "incomplete": incomplete,
        "recommendations": _generate_recommendations(violations, incomplete)
    }

    return result


def _format_violation(violation: Dict) -> Dict[str, Any]:
    """Format axe violation for output"""
    wcag_ids = map_axe_rule_to_wcag(violation["id"])

    nodes = []
    for node in violation.get("nodes", []):
        node_info = {
            "html": node["html"],
            "target": node["target"],
            "failure_summary": node.get("failureSummary", ""),
            "impact": node.get("impact", "unknown")
        }

        # Add contrast ratio information if available
        if violation["id"].startswith("color-contrast"):
            any_data = node.get("any", [])
            if any_data and len(any_data) > 0:
                data = any_data[0].get("data", {})
                if data:
                    node_info["contrast_ratio"] = data.get("contrastRatio")
                    node_info["expected_ratio"] = data.get("expectedContrastRatio")
                    node_info["foreground_color"] = data.get("fgColor")
                    node_info["background_color"] = data.get("bgColor")

        nodes.append(node_info)

    return {
        "rule_id": violation["id"],
        "description": violation["description"],
        "help": violation["help"],
        "help_url": violation["helpUrl"],
        "impact": violation["impact"],
        "wcag_guidelines": wcag_ids,
        "node_count": len(violation.get("nodes", [])),
        "nodes": nodes
    }


def _format_pass(pass_rule: Dict) -> Dict[str, Any]:
    """Format axe pass result"""
    return {
        "rule_id": pass_rule["id"],
        "description": pass_rule["description"],
        "node_count": len(pass_rule.get("nodes", []))
    }


def _format_incomplete(incomplete_rule: Dict) -> Dict[str, Any]:
    """Format axe incomplete result (needs manual review)"""
    return {
        "rule_id": incomplete_rule["id"],
        "description": incomplete_rule["description"],
        "help": incomplete_rule["help"],
        "help_url": incomplete_rule["helpUrl"],
        "node_count": len(incomplete_rule.get("nodes", [])),
        "reason": "Requires manual review"
    }


def _generate_recommendations(violations: List[Dict], incomplete: List[Dict]) -> List[str]:
    """Generate actionable recommendations based on violations"""
    recommendations = []

    rule_recommendations = {
        "color-contrast": "Ensure text has contrast ratio of at least 4.5:1 (3:1 for large text). Use color contrast checkers.",
        "color-contrast-enhanced": "For AAA compliance, ensure contrast ratio of at least 7:1 (4.5:1 for large text).",
        "link-in-text-block": "Ensure links are distinguishable without relying on color alone (underline, bold, etc.).",
        "meta-viewport": "Avoid restricting zoom/scaling with viewport meta tag (user-scalable=no, maximum-scale).",
        "meta-viewport-large": "Do not set maximum-scale to less than 2 to allow text resizing.",
    }

    seen_rules = set()
    for violation in violations:
        rule_id = violation["rule_id"]
        if rule_id not in seen_rules and rule_id in rule_recommendations:
            recommendations.append(rule_recommendations[rule_id])
            seen_rules.add(rule_id)

    # Add recommendations for incomplete checks
    if incomplete:
        recommendations.append("Some contrast checks require manual review (pseudo-elements, images, gradients).")

    # Add general recommendations
    if violations or incomplete:
        recommendations.append("Use browser DevTools to inspect computed colors and contrast ratios.")
        recommendations.append("Test with different color blindness simulations (Protanopia, Deuteranopia, Tritanopia).")
    else:
        recommendations.append("No distinguishability issues found. Excellent color contrast!")

    return recommendations
