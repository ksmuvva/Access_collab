"""
Output formatters for terminal display
"""

import json
from typing import Dict, Any
from datetime import datetime


def format_scan_result(result: Dict[str, Any], tool_name: str) -> str:
    """
    Format a single scan result for terminal display

    Args:
        result: Scan result from MCP tool
        tool_name: Name of the tool that produced the result

    Returns:
        Formatted string for terminal output
    """
    if isinstance(result, str):
        # If result is already a string, return it
        return result

    output = []

    # Header
    output.append("\n" + "═" * 70)
    output.append(f"  {result.get('tool', tool_name).replace('_', ' ').title()}")
    output.append("═" * 70)

    # URL
    url = result.get('url', 'Unknown')
    output.append(f"\n📍 URL: {url}")

    # WCAG Guidelines
    wcag = result.get('wcag_guideline') or result.get('wcag_guidelines', [])
    if wcag:
        if isinstance(wcag, list):
            output.append(f"📋 WCAG: {', '.join(wcag)}")
        else:
            output.append(f"📋 WCAG: {wcag}")

    # Level
    level = result.get('scan_level', 'AA')
    output.append(f"🎯 Level: {level}")

    # Summary
    summary = result.get('summary', {})
    if summary:
        output.append("\n" + "─" * 70)
        output.append("SUMMARY")
        output.append("─" * 70)

        total_violations = summary.get('total_violations', 0)
        total_issues = summary.get('total_issues', 0)
        critical_issues = summary.get('critical_issues', 0)
        passed = summary.get('passed_checks', 0)

        # Status emoji
        if total_violations == 0:
            status = "✅ PASS"
        elif critical_issues > 0:
            status = "❌ FAIL"
        else:
            status = "⚠️  PARTIAL"

        output.append(f"\n{status}")
        output.append(f"  Total Violations:    {total_violations}")
        output.append(f"  Total Issues:        {total_issues}")
        output.append(f"  Critical Issues:     {critical_issues}")
        output.append(f"  Passed Checks:       {passed}")

    # Violations
    violations = result.get('violations', [])
    if violations:
        output.append("\n" + "─" * 70)
        output.append("TOP VIOLATIONS")
        output.append("─" * 70)

        for i, violation in enumerate(violations[:5], 1):  # Show top 5
            impact = violation.get('impact', 'unknown').upper()
            impact_emoji = {
                'CRITICAL': '🔴',
                'SERIOUS': '🟠',
                'MODERATE': '🟡',
                'MINOR': '🔵'
            }.get(impact, '⚪')

            output.append(f"\n{i}. {impact_emoji} {violation.get('description', 'Unknown issue')}")
            output.append(f"   Rule: {violation.get('rule_id', 'unknown')}")
            output.append(f"   Impact: {impact}")
            output.append(f"   Affected: {violation.get('node_count', 0)} element(s)")

            # Show WCAG guidelines if available
            wcag_ids = violation.get('wcag_guidelines', [])
            if wcag_ids:
                output.append(f"   WCAG: {', '.join(wcag_ids)}")

    # Recommendations
    recommendations = result.get('recommendations', [])
    if recommendations:
        output.append("\n" + "─" * 70)
        output.append("💡 RECOMMENDATIONS")
        output.append("─" * 70)

        for i, rec in enumerate(recommendations[:5], 1):  # Show top 5
            output.append(f"\n{i}. {rec}")

    output.append("\n" + "═" * 70 + "\n")

    return "\n".join(output)


def format_report(result: Dict[str, Any], output_format: str = "json") -> str:
    """
    Format a comprehensive report

    Args:
        result: Report result from generate_accessibility_report
        output_format: Output format (json, markdown, html)

    Returns:
        Formatted report
    """
    if isinstance(result, str):
        # If result is already formatted (markdown/html), return it
        if output_format in ["markdown", "html"]:
            return "\n✅ Report generated:\n\n" + result
        # Try to parse JSON string
        try:
            result = json.loads(result)
        except:
            return result

    if output_format == "json":
        return format_report_json(result)
    elif output_format == "markdown":
        return "\n✅ Report generated in Markdown format.\n\n" + result
    elif output_format == "html":
        return "\n✅ Report generated in HTML format.\n\n" + result
    else:
        return format_report_json(result)


def format_report_json(result: Dict[str, Any]) -> str:
    """Format report as pretty terminal output"""
    output = []

    # Header
    output.append("\n" + "╔" + "═" * 68 + "╗")
    output.append("║" + " " * 20 + "ACCESSIBILITY REPORT" + " " * 28 + "║")
    output.append("╚" + "═" * 68 + "╝")

    # Metadata
    metadata = result.get('report_metadata', {})
    output.append(f"\n📅 Generated: {metadata.get('generated_at', 'Unknown')}")
    output.append(f"📍 URL: {metadata.get('url', 'Unknown')}")
    output.append(f"🎯 WCAG Level: {metadata.get('wcag_level', 'AA')}")
    output.append(f"✅ Scans Completed: {metadata.get('scans_completed', 0)}")

    # Summary
    summary = result.get('summary', {})
    output.append("\n" + "─" * 70)
    output.append("OVERALL SUMMARY")
    output.append("─" * 70)

    status = summary.get('compliance_status', 'UNKNOWN')
    score = summary.get('compliance_score', 0)

    status_emoji = {
        'PASS': '✅',
        'PARTIAL': '⚠️',
        'FAIL': '❌'
    }.get(status, '⚪')

    output.append(f"\n{status_emoji} Status: {status}")
    output.append(f"📊 Compliance Score: {score:.1f}%")
    output.append(f"🔴 Total Violations: {summary.get('total_violations', 0)}")
    output.append(f"⚠️  Critical Issues: {summary.get('critical_issues', 0)}")
    output.append(f"✅ Passed Checks: {summary.get('total_passed_checks', 0)}")

    # Violations by category
    violations_by_cat = result.get('violations_by_category', {})
    if violations_by_cat:
        output.append("\n" + "─" * 70)
        output.append("VIOLATIONS BY CATEGORY")
        output.append("─" * 70)

        for category, count in violations_by_cat.items():
            cat_name = category.replace('_', ' ').title()
            bar = "█" * min(count, 20)
            output.append(f"\n{cat_name:25} {bar} {count}")

    # Top violations
    top_violations = result.get('top_violations', [])
    if top_violations:
        output.append("\n" + "─" * 70)
        output.append("TOP VIOLATIONS (by impact)")
        output.append("─" * 70)

        for i, violation in enumerate(top_violations[:10], 1):
            impact = violation.get('impact', 'unknown').upper()
            impact_emoji = {
                'CRITICAL': '🔴',
                'SERIOUS': '🟠',
                'MODERATE': '🟡',
                'MINOR': '🔵'
            }.get(impact, '⚪')

            output.append(f"\n{i}. {impact_emoji} {violation.get('description', 'Unknown')}")
            output.append(f"   Rule: {violation.get('rule_id', 'unknown')}")
            output.append(f"   Category: {violation.get('scan', 'unknown')}")
            output.append(f"   Affected: {violation.get('node_count', 0)} element(s)")
            output.append(f"   WCAG: {', '.join(violation.get('wcag_guidelines', []))}")

    # Recommendations
    recommendations = result.get('recommendations', [])
    if recommendations:
        output.append("\n" + "─" * 70)
        output.append("💡 KEY RECOMMENDATIONS")
        output.append("─" * 70)

        for i, rec in enumerate(recommendations[:10], 1):
            output.append(f"\n{i}. {rec}")

    # Save option
    output.append("\n" + "─" * 70)
    output.append("\n💾 To save this report:")
    output.append("   • JSON:     Use --format json > report.json")
    output.append("   • Markdown: Use --format markdown > report.md")
    output.append("   • HTML:     Use --format html > report.html")

    output.append("\n" + "═" * 70 + "\n")

    return "\n".join(output)


def format_error(error_message: str) -> str:
    """Format error message"""
    return f"\n❌ ERROR: {error_message}\n"


def format_loading(message: str) -> str:
    """Format loading message"""
    return f"🔍 {message}..."


def format_success(message: str) -> str:
    """Format success message"""
    return f"✅ {message}"
