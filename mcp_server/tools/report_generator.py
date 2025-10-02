"""
Report Generator Tool
Generates comprehensive accessibility reports aggregating multiple scans
"""

import json
import os
from typing import Optional, Dict, Any, List
from datetime import datetime

from .text_alternatives import scan_text_alternatives
from .keyboard_accessible import scan_keyboard_accessible
from .distinguishable import scan_distinguishable
from .navigable import scan_navigable
from .wave_scanner import scan_with_wave
from .lighthouse_scanner import scan_with_lighthouse
from .pa11y_scanner import scan_with_pa11y
from .accessibility_insights import scan_with_accessibility_insights


async def generate_accessibility_report(
    url: str,
    scan_types: List[str] = ["all"],
    level: str = "AA",
    format: str = "json"
) -> str:
    """
    Generate comprehensive accessibility report

    Args:
        url: URL to scan
        scan_types: Types of scans to run
        level: WCAG conformance level
        format: Output format (json, markdown, html)

    Returns:
        Formatted report string
    """

    # Determine which scans to run
    run_all = "all" in scan_types
    scans_to_run = {
        "text_alternatives": run_all or "text_alternatives" in scan_types,
        "keyboard": run_all or "keyboard" in scan_types,
        "distinguishable": run_all or "distinguishable" in scan_types,
        "navigable": run_all or "navigable" in scan_types,
        "wave": run_all or "wave" in scan_types,
        "lighthouse": run_all or "lighthouse" in scan_types,
        "pa11y": run_all or "pa11y" in scan_types,
        "accessibility_insights": run_all or "accessibility_insights" in scan_types,
    }

    # Run scans
    results = {}
    errors = {}

    # Core axe-core tools
    if scans_to_run["text_alternatives"]:
        try:
            results["text_alternatives"] = await scan_text_alternatives(url=url, level=level)
        except Exception as e:
            errors["text_alternatives"] = str(e)

    if scans_to_run["keyboard"]:
        try:
            results["keyboard"] = await scan_keyboard_accessible(url=url, level=level)
        except Exception as e:
            errors["keyboard"] = str(e)

    if scans_to_run["distinguishable"]:
        try:
            results["distinguishable"] = await scan_distinguishable(url=url, level=level)
        except Exception as e:
            errors["distinguishable"] = str(e)

    if scans_to_run["navigable"]:
        try:
            results["navigable"] = await scan_navigable(url=url, level=level)
        except Exception as e:
            errors["navigable"] = str(e)

    # Extended tools
    if scans_to_run["wave"]:
        try:
            # Get WAVE API key from environment
            wave_api_key = os.getenv("WAVE_API_KEY", "4p4Jstyu5850")
            results["wave"] = await scan_with_wave(url=url, level=level, api_key=wave_api_key)
        except Exception as e:
            errors["wave"] = str(e)

    if scans_to_run["lighthouse"]:
        try:
            results["lighthouse"] = await scan_with_lighthouse(url=url, level=level)
        except Exception as e:
            errors["lighthouse"] = str(e)

    if scans_to_run["pa11y"]:
        try:
            results["pa11y"] = await scan_with_pa11y(url=url, level=level)
        except Exception as e:
            errors["pa11y"] = str(e)

    if scans_to_run["accessibility_insights"]:
        try:
            results["accessibility_insights"] = await scan_with_accessibility_insights(url=url, level=level)
        except Exception as e:
            errors["accessibility_insights"] = str(e)

    # Aggregate results
    report_data = _aggregate_results(url, level, results, errors)

    # Format output
    if format == "json":
        return json.dumps(report_data, indent=2)
    elif format == "markdown":
        return _format_markdown(report_data)
    elif format == "html":
        return _format_html(report_data)
    else:
        return json.dumps(report_data, indent=2)


def _aggregate_results(
    url: str,
    level: str,
    results: Dict[str, Any],
    errors: Dict[str, str]
) -> Dict[str, Any]:
    """Aggregate scan results into comprehensive report"""

    total_violations = 0
    total_issues = 0
    critical_issues = 0
    total_passed = 0
    all_violations = []
    all_recommendations = []

    for scan_name, scan_result in results.items():
        summary = scan_result.get("summary", {})
        total_violations += summary.get("total_violations", 0)
        total_issues += summary.get("total_issues", 0)
        critical_issues += summary.get("critical_issues", 0)
        total_passed += summary.get("passed_checks", 0)

        # Collect violations
        for violation in scan_result.get("violations", []):
            all_violations.append({
                "scan": scan_name,
                "rule_id": violation["rule_id"],
                "description": violation["description"],
                "impact": violation["impact"],
                "node_count": violation["node_count"],
                "wcag_guidelines": violation.get("wcag_guidelines", [])
            })

        # Collect recommendations
        all_recommendations.extend(scan_result.get("recommendations", []))

    # Calculate compliance score (simple metric)
    total_checks = total_violations + total_passed
    compliance_score = (total_passed / total_checks * 100) if total_checks > 0 else 0

    # Determine compliance level
    if total_violations == 0:
        compliance_status = "PASS"
    elif critical_issues == 0:
        compliance_status = "PARTIAL"
    else:
        compliance_status = "FAIL"

    return {
        "report_metadata": {
            "generated_at": datetime.utcnow().isoformat(),
            "url": url,
            "wcag_level": level,
            "scans_completed": len(results),
            "scans_failed": len(errors)
        },
        "summary": {
            "compliance_status": compliance_status,
            "compliance_score": round(compliance_score, 2),
            "total_violations": total_violations,
            "total_issues": total_issues,
            "critical_issues": critical_issues,
            "total_passed_checks": total_passed
        },
        "violations_by_category": _get_violations_by_category(results),
        "top_violations": sorted(
            all_violations,
            key=lambda x: {"critical": 4, "serious": 3, "moderate": 2, "minor": 1}.get(x["impact"], 0),
            reverse=True
        )[:10],
        "recommendations": _deduplicate_recommendations(all_recommendations),
        "detailed_results": results,
        "errors": errors if errors else None
    }


def _get_violations_by_category(results: Dict[str, Any]) -> Dict[str, int]:
    """
    Extract violation counts from each scan result
    Handles different naming conventions across tools
    """
    violations = {}
    
    for scan_name, scan_result in results.items():
        summary = scan_result.get("summary", {})
        
        # Try different possible keys for violation count
        count = (
            summary.get("total_violations") or
            summary.get("violations") or
            summary.get("errors") or
            summary.get("total_issues") or
            0
        )
        
        violations[scan_name] = count
    
    return violations


def _deduplicate_recommendations(recommendations: List[Any]) -> List[str]:
    """Deduplicate recommendations, converting dicts to strings if needed"""
    seen = set()
    unique_recs = []
    
    for rec in recommendations:
        # Convert dict to string representation
        if isinstance(rec, dict):
            rec_str = json.dumps(rec, sort_keys=True)
        else:
            rec_str = str(rec)
        
        if rec_str not in seen:
            seen.add(rec_str)
            # Keep original string recommendations, convert dicts back
            if isinstance(rec, dict):
                unique_recs.append(rec)
            else:
                unique_recs.append(rec)
    
    return unique_recs


def _format_markdown(report_data: Dict[str, Any]) -> str:
    """Format report as Markdown"""
    metadata = report_data["report_metadata"]
    summary = report_data["summary"]

    md = f"""# Accessibility Report

## Scan Information
- **URL**: {metadata['url']}
- **WCAG Level**: {metadata['wcag_level']}
- **Generated**: {metadata['generated_at']}
- **Scans Completed**: {metadata['scans_completed']}

## Summary
- **Compliance Status**: {summary['compliance_status']}
- **Compliance Score**: {summary['compliance_score']}%
- **Total Violations**: {summary['total_violations']}
- **Total Issues**: {summary['total_issues']}
- **Critical Issues**: {summary['critical_issues']}
- **Passed Checks**: {summary['total_passed_checks']}

## Violations by Category
"""

    for category, count in report_data["violations_by_category"].items():
        md += f"- **{category.replace('_', ' ').title()}**: {count} violations\n"

    md += "\n## Top Violations\n\n"

    for i, violation in enumerate(report_data["top_violations"], 1):
        md += f"### {i}. {violation['description']}\n"
        md += f"- **Impact**: {violation['impact']}\n"
        md += f"- **Rule**: {violation['rule_id']}\n"
        md += f"- **Affected Elements**: {violation['node_count']}\n"
        md += f"- **WCAG Guidelines**: {', '.join(violation['wcag_guidelines'])}\n\n"

    md += "## Recommendations\n\n"
    for i, rec in enumerate(report_data["recommendations"], 1):
        md += f"{i}. {rec}\n"

    return md


def _format_html(report_data: Dict[str, Any]) -> str:
    """Format report as HTML"""
    metadata = report_data["report_metadata"]
    summary = report_data["summary"]

    status_color = {
        "PASS": "#4CAF50",
        "PARTIAL": "#FF9800",
        "FAIL": "#F44336"
    }.get(summary["compliance_status"], "#999")

    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Accessibility Report - {metadata['url']}</title>
    <style>
        body {{ font-family: Arial, sans-serif; margin: 20px; line-height: 1.6; }}
        .header {{ background: #333; color: white; padding: 20px; border-radius: 5px; }}
        .summary {{ background: #f4f4f4; padding: 20px; margin: 20px 0; border-radius: 5px; }}
        .status {{ display: inline-block; padding: 5px 15px; border-radius: 3px; color: white; background: {status_color}; }}
        .violation {{ border-left: 4px solid #F44336; padding: 10px; margin: 10px 0; background: #fff3f3; }}
        .critical {{ border-left-color: #F44336; }}
        .serious {{ border-left-color: #FF9800; }}
        .moderate {{ border-left-color: #FFC107; }}
        .minor {{ border-left-color: #2196F3; }}
        table {{ width: 100%; border-collapse: collapse; margin: 20px 0; }}
        th, td {{ border: 1px solid #ddd; padding: 12px; text-align: left; }}
        th {{ background: #333; color: white; }}
    </style>
</head>
<body>
    <div class="header">
        <h1>Accessibility Report</h1>
        <p><strong>URL:</strong> {metadata['url']}</p>
        <p><strong>WCAG Level:</strong> {metadata['wcag_level']} | <strong>Generated:</strong> {metadata['generated_at']}</p>
    </div>

    <div class="summary">
        <h2>Summary</h2>
        <p><span class="status">{summary['compliance_status']}</span> Compliance Score: <strong>{summary['compliance_score']}%</strong></p>
        <table>
            <tr>
                <th>Metric</th>
                <th>Count</th>
            </tr>
            <tr>
                <td>Total Violations</td>
                <td>{summary['total_violations']}</td>
            </tr>
            <tr>
                <td>Total Issues</td>
                <td>{summary['total_issues']}</td>
            </tr>
            <tr>
                <td>Critical Issues</td>
                <td>{summary['critical_issues']}</td>
            </tr>
            <tr>
                <td>Passed Checks</td>
                <td>{summary['total_passed_checks']}</td>
            </tr>
        </table>
    </div>

    <h2>Top Violations</h2>
"""

    for violation in report_data["top_violations"]:
        html += f"""
    <div class="violation {violation['impact']}">
        <h3>{violation['description']}</h3>
        <p><strong>Impact:</strong> {violation['impact']} | <strong>Rule:</strong> {violation['rule_id']}</p>
        <p><strong>Affected Elements:</strong> {violation['node_count']}</p>
        <p><strong>WCAG Guidelines:</strong> {', '.join(violation['wcag_guidelines'])}</p>
    </div>
"""

    html += """
    <h2>Recommendations</h2>
    <ol>
"""
    for rec in report_data["recommendations"]:
        html += f"        <li>{rec}</li>\n"

    html += """
    </ol>
</body>
</html>
"""

    return html
