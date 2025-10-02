"""
Text Alternatives Tool
Checks WCAG 2.2 Success Criterion 1.1.1 - Non-text Content
"""

import json
from typing import Optional, Dict, Any, List

from ..utils.browser_helper import scan_with_axe
from ..utils.wcag_guidelines import get_guideline, map_axe_rule_to_wcag


async def scan_text_alternatives(
    url: Optional[str] = None,
    html_content: Optional[str] = None,
    level: str = "AA"
) -> Dict[str, Any]:
    """
    Scan for text alternatives issues

    Checks:
    - Images without alt text
    - Form inputs without labels
    - Buttons without accessible names
    - ARIA labels
    - Image maps
    - Object/embed alternatives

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

    # Filter for text alternatives issues
    text_alt_rules = [
        "image-alt",
        "input-image-alt",
        "area-alt",
        "object-alt",
        "button-name",
        "link-name",
        "label",
        "label-title-only",
    ]

    violations = []
    passes = []

    for violation in axe_results.get("violations", []):
        if violation["id"] in text_alt_rules:
            violations.append(_format_violation(violation))

    for pass_rule in axe_results.get("passes", []):
        if pass_rule["id"] in text_alt_rules:
            passes.append(_format_pass(pass_rule))

    # Calculate statistics
    total_issues = sum(len(v.get("nodes", [])) for v in violations)
    critical_issues = sum(
        len(v.get("nodes", []))
        for v in violations
        if v.get("impact") in ["critical", "serious"]
    )

    result = {
        "tool": "scan_text_alternatives",
        "wcag_guideline": "1.1.1",
        "guideline_info": {
            "id": "1.1.1",
            "level": "A",
            "title": "Non-text Content",
            "description": "All non-text content has a text alternative"
        },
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
        "image-alt": "Add meaningful alt text to all images. Use alt='' for decorative images.",
        "input-image-alt": "Add alt attributes to image input buttons describing their function.",
        "button-name": "Ensure all buttons have accessible names using text content, aria-label, or aria-labelledby.",
        "link-name": "Provide descriptive text for all links. Avoid 'click here' or empty links.",
        "label": "Associate form labels with inputs using <label for='id'> or aria-labelledby.",
        "area-alt": "Add alt text to all <area> elements in image maps.",
        "object-alt": "Provide text alternatives for <object> and <embed> elements.",
    }

    seen_rules = set()
    for violation in violations:
        rule_id = violation["rule_id"]
        if rule_id not in seen_rules and rule_id in rule_recommendations:
            recommendations.append(rule_recommendations[rule_id])
            seen_rules.add(rule_id)

    if not recommendations:
        recommendations.append("No text alternative issues found. Great job!")

    return recommendations
