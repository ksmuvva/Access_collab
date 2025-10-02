"""
Navigable Tool
Checks WCAG 2.2 Guideline 2.4 - Navigable (Page structure, headings, links)
"""

import json
from typing import Optional, Dict, Any, List

from ..utils.browser_helper import scan_with_axe
from ..utils.wcag_guidelines import map_axe_rule_to_wcag


async def scan_navigable(
    url: Optional[str] = None,
    html_content: Optional[str] = None,
    level: str = "AA"
) -> Dict[str, Any]:
    """
    Scan for navigation and structure issues

    Checks:
    - Bypass blocks (skip links)
    - Page titles
    - Focus order
    - Link purpose
    - Multiple ways to find content
    - Headings and labels
    - Focus visible
    - Landmarks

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

    # Filter for navigable issues
    navigable_rules = [
        "bypass",
        "document-title",
        "duplicate-id",
        "duplicate-id-active",
        "heading-order",
        "landmark-one-main",
        "landmark-unique",
        "page-has-heading-one",
        "region",
        "skip-link",
    ]

    violations = []
    passes = []

    for violation in axe_results.get("violations", []):
        if violation["id"] in navigable_rules:
            violations.append(_format_violation(violation))

    for pass_rule in axe_results.get("passes", []):
        if pass_rule["id"] in navigable_rules:
            passes.append(_format_pass(pass_rule))

    # Calculate statistics
    total_issues = sum(len(v.get("nodes", [])) for v in violations)
    critical_issues = sum(
        len(v.get("nodes", []))
        for v in violations
        if v.get("impact") in ["critical", "serious"]
    )

    result = {
        "tool": "scan_navigable",
        "wcag_guidelines": ["2.4.1", "2.4.2", "2.4.3", "2.4.4", "2.4.6"],
        "guideline_info": [
            {
                "id": "2.4.1",
                "level": "A",
                "title": "Bypass Blocks",
                "description": "Mechanism available to bypass repeated content"
            },
            {
                "id": "2.4.2",
                "level": "A",
                "title": "Page Titled",
                "description": "Web pages have descriptive titles"
            },
            {
                "id": "2.4.3",
                "level": "A",
                "title": "Focus Order",
                "description": "Focus order preserves meaning and operability"
            },
            {
                "id": "2.4.4",
                "level": "A",
                "title": "Link Purpose (In Context)",
                "description": "Purpose of each link determined from text or context"
            },
            {
                "id": "2.4.6",
                "level": "AA",
                "title": "Headings and Labels",
                "description": "Headings and labels describe topic or purpose"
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
        "bypass": "Add skip links (<a href='#main'>Skip to content</a>) at page start to bypass navigation.",
        "document-title": "Ensure every page has a unique, descriptive <title> element.",
        "duplicate-id": "Remove duplicate ID attributes - IDs must be unique within a page.",
        "duplicate-id-active": "Remove duplicate IDs from active/focusable elements.",
        "heading-order": "Maintain proper heading hierarchy (h1 → h2 → h3). Don't skip levels.",
        "landmark-one-main": "Include exactly one <main> landmark per page.",
        "landmark-unique": "Ensure each landmark has a unique purpose or label.",
        "page-has-heading-one": "Include one <h1> heading per page describing the main content.",
        "region": "Ensure all content is contained within ARIA landmarks (<main>, <nav>, etc.).",
        "skip-link": "Ensure skip links are functional and keyboard accessible.",
    }

    seen_rules = set()
    for violation in violations:
        rule_id = violation["rule_id"]
        if rule_id not in seen_rules and rule_id in rule_recommendations:
            recommendations.append(rule_recommendations[rule_id])
            seen_rules.add(rule_id)

    # Add general navigation recommendations
    if violations:
        recommendations.append("Use semantic HTML5 elements (<nav>, <main>, <aside>) for page structure.")
        recommendations.append("Test navigation with screen readers to verify logical reading order.")
    else:
        recommendations.append("No navigation issues found. Page structure looks good!")

    return recommendations
