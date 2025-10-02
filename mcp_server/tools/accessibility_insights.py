"""
Accessibility Insights (Microsoft) Scanner
Integration with Accessibility Insights for enterprise-grade accessibility testing

Tool Purpose: Accessibility Insights by Microsoft provides comprehensive testing
- Automated accessibility checks
- Assisted manual testing guidance
- WCAG 2.1 and Section 508 compliance
- Detailed issue reports with remediation guidance
- Enterprise-ready reporting

Official Website: https://accessibilityinsights.io/
Documentation: https://github.com/microsoft/accessibility-insights-web
"""

import asyncio
import logging
import json
from typing import Dict, Any, Optional
from pathlib import Path

logger = logging.getLogger(__name__)


class AccessibilityInsightsScanner:
    """Microsoft Accessibility Insights integration"""
    
    def __init__(self):
        """Initialize Accessibility Insights Scanner"""
        # Accessibility Insights uses axe-core under the hood
        # We'll leverage existing browser helper for scanning
        pass
    
    async def scan_url(self, url: str, scan_type: str = "automated") -> Dict[str, Any]:
        """
        Scan URL with Accessibility Insights approach
        
        Args:
            url: Website URL to scan
            scan_type: Type of scan (automated, assisted, manual)
            
        Returns:
            Accessibility Insights scan results
        """
        from ..utils.browser_helper import BrowserHelper
        
        try:
            async with BrowserHelper(headless=True) as browser:
                await browser.load_url(url)
                
                # Run comprehensive axe scan (Accessibility Insights uses axe-core)
                axe_results = await browser.run_axe()
                
                return self._process_ai_results(axe_results, url, scan_type)
                
        except Exception as e:
            logger.error(f"Accessibility Insights scan failed: {str(e)}")
            return {"error": str(e)}
    
    def _process_ai_results(self, axe_results: Dict[str, Any], url: str, scan_type: str) -> Dict[str, Any]:
        """Process results in Accessibility Insights format"""
        
        violations = axe_results.get("violations", [])
        passes = axe_results.get("passes", [])
        incomplete = axe_results.get("incomplete", [])
        
        return {
            "tool": "Accessibility Insights",
            "powered_by": "axe-core",
            "url": url,
            "scan_type": scan_type,
            "summary": {
                "total_rules_tested": len(violations) + len(passes) + len(incomplete),
                "violations": len(violations),
                "passed_rules": len(passes),
                "needs_review": len(incomplete),
                "compliance_score": self._calculate_compliance_score(axe_results)
            },
            "wcag_compliance": self._map_to_wcag(violations),
            "section_508": self._map_to_section_508(violations),
            "issues_by_severity": self._categorize_by_severity(violations),
            "issues_by_impact": self._categorize_by_impact(violations),
            "detailed_results": {
                "violations": self._format_violations(violations),
                "needs_review": self._format_incomplete(incomplete),
                "passed": len(passes)
            },
            "recommendations": self._generate_ai_recommendations(violations),
            "assisted_testing_guide": self._get_assisted_testing_guide(incomplete)
        }
    
    def _calculate_compliance_score(self, axe_results: Dict[str, Any]) -> float:
        """Calculate overall compliance score"""
        violations = len(axe_results.get("violations", []))
        passes = len(axe_results.get("passes", []))
        
        total = violations + passes
        if total == 0:
            return 100.0
        
        return round((passes / total) * 100, 2)
    
    def _map_to_wcag(self, violations: list) -> Dict[str, Any]:
        """Map violations to WCAG 2.1/2.2 guidelines"""
        
        wcag_map = {}
        level_counts = {"A": 0, "AA": 0, "AAA": 0}
        
        for violation in violations:
            tags = violation.get("tags", [])
            wcag_tags = [tag for tag in tags if tag.startswith("wcag")]
            
            for tag in wcag_tags:
                # Extract guideline (e.g., "wcag2aa" -> "AA", "wcag111" -> "1.1.1")
                if "wcag2a" in tag.lower():
                    level_counts["A"] += 1
                elif "wcag2aa" in tag.lower():
                    level_counts["AA"] += 1
                elif "wcag2aaa" in tag.lower():
                    level_counts["AAA"] += 1
                
                # Extract guideline number
                guideline = tag.replace("wcag", "").replace("a", "").replace("aa", "").replace("aaa", "")
                if guideline and len(guideline) >= 3:
                    formatted = f"{guideline[0]}.{guideline[1]}.{guideline[2:]}"
                    wcag_map[formatted] = wcag_map.get(formatted, 0) + 1
        
        return {
            "affected_guidelines": sorted(list(wcag_map.keys())),
            "violations_by_guideline": wcag_map,
            "violations_by_level": level_counts,
            "wcag_version": "2.2"
        }
    
    def _map_to_section_508(self, violations: list) -> Dict[str, Any]:
        """Map violations to Section 508 standards"""
        
        section_508_map = {}
        
        for violation in violations:
            tags = violation.get("tags", [])
            section_508_tags = [tag for tag in tags if "section508" in tag]
            
            for tag in section_508_tags:
                section_508_map[tag] = section_508_map.get(tag, 0) + 1
        
        return {
            "affected_sections": sorted(list(section_508_map.keys())),
            "violations_by_section": section_508_map,
            "total_section_508_violations": sum(section_508_map.values())
        }
    
    def _categorize_by_severity(self, violations: list) -> Dict[str, int]:
        """Categorize violations by severity"""
        severity_map = {
            "critical": 0,
            "serious": 0,
            "moderate": 0,
            "minor": 0
        }
        
        for violation in violations:
            impact = violation.get("impact", "moderate")
            if impact == "critical":
                severity_map["critical"] += len(violation.get("nodes", []))
            elif impact == "serious":
                severity_map["serious"] += len(violation.get("nodes", []))
            elif impact == "moderate":
                severity_map["moderate"] += len(violation.get("nodes", []))
            else:
                severity_map["minor"] += len(violation.get("nodes", []))
        
        return severity_map
    
    def _categorize_by_impact(self, violations: list) -> Dict[str, list]:
        """Categorize violations by impact area"""
        categories = {
            "visual": [],
            "keyboard": [],
            "screen_reader": [],
            "cognitive": [],
            "other": []
        }
        
        for violation in violations:
            tags = violation.get("tags", [])
            
            if any(tag in tags for tag in ["color", "contrast"]):
                categories["visual"].append(violation["id"])
            elif any(tag in tags for tag in ["keyboard", "focus"]):
                categories["keyboard"].append(violation["id"])
            elif any(tag in tags for tag in ["aria", "alt-text", "label"]):
                categories["screen_reader"].append(violation["id"])
            elif any(tag in tags for tag in ["language", "timing"]):
                categories["cognitive"].append(violation["id"])
            else:
                categories["other"].append(violation["id"])
        
        return categories
    
    def _format_violations(self, violations: list) -> list:
        """Format violations for detailed reporting"""
        formatted = []
        
        for violation in violations:
            formatted.append({
                "rule": violation.get("id", ""),
                "description": violation.get("description", ""),
                "help": violation.get("help", ""),
                "help_url": violation.get("helpUrl", ""),
                "impact": violation.get("impact", ""),
                "tags": violation.get("tags", []),
                "occurrences": len(violation.get("nodes", [])),
                "affected_elements": [
                    {
                        "html": node.get("html", ""),
                        "target": node.get("target", []),
                        "failure_summary": node.get("failureSummary", "")
                    }
                    for node in violation.get("nodes", [])[:5]  # Limit to first 5
                ]
            })
        
        return formatted
    
    def _format_incomplete(self, incomplete: list) -> list:
        """Format incomplete items that need manual review"""
        formatted = []
        
        for item in incomplete:
            formatted.append({
                "rule": item.get("id", ""),
                "description": item.get("description", ""),
                "help": item.get("help", ""),
                "occurrences": len(item.get("nodes", [])),
                "manual_check_required": True
            })
        
        return formatted
    
    def _generate_ai_recommendations(self, violations: list) -> list:
        """Generate Microsoft-style recommendations"""
        recommendations = []
        
        # Group by priority
        critical = [v for v in violations if v.get("impact") == "critical"]
        serious = [v for v in violations if v.get("impact") == "serious"]
        
        # Critical issues first
        for violation in critical:
            recommendations.append({
                "priority": "Critical",
                "rule": violation.get("id", ""),
                "issue": violation.get("description", ""),
                "how_to_fix": violation.get("help", ""),
                "wcag_criteria": [tag for tag in violation.get("tags", []) if "wcag" in tag],
                "learn_more": violation.get("helpUrl", ""),
                "affected_count": len(violation.get("nodes", []))
            })
        
        # Serious issues
        for violation in serious:
            recommendations.append({
                "priority": "Serious",
                "rule": violation.get("id", ""),
                "issue": violation.get("description", ""),
                "how_to_fix": violation.get("help", ""),
                "wcag_criteria": [tag for tag in violation.get("tags", []) if "wcag" in tag],
                "learn_more": violation.get("helpUrl", ""),
                "affected_count": len(violation.get("nodes", []))
            })
        
        return recommendations[:15]  # Top 15 recommendations
    
    def _get_assisted_testing_guide(self, incomplete: list) -> Dict[str, Any]:
        """Provide guided manual testing recommendations"""
        return {
            "message": "Some issues require manual verification",
            "items_to_review": len(incomplete),
            "manual_tests": [
                {
                    "test": "Keyboard Navigation",
                    "description": "Verify all interactive elements are keyboard accessible",
                    "steps": ["Tab through all interactive elements", "Verify focus is visible", "Test keyboard shortcuts"]
                },
                {
                    "test": "Screen Reader",
                    "description": "Test with screen reader (NVDA, JAWS, or Narrator)",
                    "steps": ["Navigate with screen reader", "Verify all content is announced", "Check ARIA labels"]
                },
                {
                    "test": "Color Contrast",
                    "description": "Verify color contrast meets WCAG standards",
                    "steps": ["Check text contrast", "Test UI component contrast", "Verify focus indicators"]
                },
                {
                    "test": "Zoom and Reflow",
                    "description": "Test at 200% zoom and different viewport sizes",
                    "steps": ["Zoom to 200%", "Verify no content loss", "Test responsive layouts"]
                }
            ]
        }


async def scan_with_accessibility_insights(url: Optional[str] = None,
                                           html_content: Optional[str] = None,
                                           level: str = "AA",
                                           scan_type: str = "automated") -> Dict[str, Any]:
    """
    Scan webpage with Accessibility Insights approach
    
    Args:
        url: Website URL to scan
        html_content: HTML content to scan
        level: WCAG level (A, AA, AAA)
        scan_type: Scan type (automated, assisted, manual)
        
    Returns:
        Accessibility Insights scan results
    """
    if not url and not html_content:
        return {"error": "Either URL or HTML content is required"}
    
    scanner = AccessibilityInsightsScanner()
    
    if url:
        results = await scanner.scan_url(url, scan_type)
    else:
        # For HTML content, we'd need to load it via browser helper
        from ..utils.browser_helper import BrowserHelper
        async with BrowserHelper(headless=True) as browser:
            await browser.load_html(html_content)
            axe_results = await browser.run_axe()
            results = scanner._process_ai_results(axe_results, "inline-html", scan_type)
    
    results["requested_level"] = level
    return results
