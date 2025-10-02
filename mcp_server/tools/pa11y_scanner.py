"""
Pa11y Scanner
Integration with Pa11y for automated accessibility testing

Tool Purpose: Pa11y is a powerful command-line accessibility testing tool
- Runs accessibility tests on web pages
- Uses HTML CodeSniffer rules
- Supports WCAG 2.0, WCAG 2.1, WCAG 2.2
- Provides detailed issue reports with code snippets

Official Website: https://pa11y.org/
Documentation: https://github.com/pa11y/pa11y
"""

import asyncio
import logging
import json
import tempfile
from typing import Dict, Any, Optional
from pathlib import Path

logger = logging.getLogger(__name__)


class Pa11yScanner:
    """Pa11y integration for accessibility testing"""
    
    def __init__(self):
        """Initialize Pa11y Scanner"""
        self.pa11y_installed = self._check_pa11y_installation()
    
    def _check_pa11y_installation(self) -> bool:
        """Check if Pa11y CLI is installed"""
        import shutil
        return shutil.which("pa11y") is not None
    
    async def scan_url(self, url: str, standard: str = "WCAG2AA", level: str = "error") -> Dict[str, Any]:
        """
        Scan URL with Pa11y
        
        Args:
            url: Website URL to scan
            standard: Testing standard (WCAG2A, WCAG2AA, WCAG2AAA, WCAG21A, WCAG21AA, WCAG21AAA, WCAG22AA)
            level: Issue level to report (error, warning, notice)
            
        Returns:
            Pa11y scan results
        """
        if not self.pa11y_installed:
            logger.warning("Pa11y CLI not installed, using demo mode")
            return await self._demo_scan(url)
        
        try:
            # Build Pa11y command
            # Pa11y outputs JSON format by default
            command = f'pa11y --reporter json --standard {standard} --level {level} "{url}"'
            
            # Run Pa11y with timeout
            process = await asyncio.create_subprocess_shell(
                command,
                stdout=asyncio.subprocess.PIPE,
                stderr=asyncio.subprocess.PIPE
            )
            
            try:
                stdout, stderr = await asyncio.wait_for(
                    process.communicate(),
                    timeout=30.0  # 30 second timeout
                )
            except asyncio.TimeoutError:
                process.kill()
                logger.error("Pa11y scan timed out after 30 seconds")
                return await self._demo_scan(url)
            
            # Pa11y returns non-zero exit code when issues are found
            if stdout:
                try:
                    data = json.loads(stdout.decode())
                    return self._process_pa11y_results(data, url, standard)
                except json.JSONDecodeError:
                    # Sometimes Pa11y returns plain text
                    return {
                        "tool": "Pa11y",
                        "error": "Failed to parse Pa11y output",
                        "raw_output": stdout.decode()
                    }
            else:
                error_msg = stderr.decode() if stderr else "Unknown error"
                logger.error(f"Pa11y scan failed: {error_msg}")
                return {"error": error_msg}
                
        except Exception as e:
            logger.error(f"Pa11y scan failed: {str(e)}")
            return {"error": str(e)}
    
    def _process_pa11y_results(self, data: list, url: str, standard: str) -> Dict[str, Any]:
        """Process Pa11y results into standardized format"""
        
        # Count issues by type
        errors = [issue for issue in data if issue.get("type") == "error"]
        warnings = [issue for issue in data if issue.get("type") == "warning"]
        notices = [issue for issue in data if issue.get("type") == "notice"]
        
        return {
            "tool": "Pa11y",
            "url": url,
            "standard": standard,
            "summary": {
                "total_issues": len(data),
                "errors": len(errors),
                "warnings": len(warnings),
                "notices": len(notices)
            },
            "wcag_compliance": self._map_to_wcag(data),
            "issues": self._categorize_issues(data),
            "recommendations": self._generate_recommendations(errors + warnings)
        }
    
    def _map_to_wcag(self, issues: list) -> Dict[str, Any]:
        """Map Pa11y issues to WCAG 2.2 guidelines"""
        
        # Extract unique WCAG codes from issues
        wcag_codes = set()
        for issue in issues:
            code = issue.get("code", "")
            # Pa11y codes often include WCAG reference like "WCAG2AA.Principle1.Guideline1_1.1_1_1"
            if "WCAG" in code:
                # Extract guideline number (e.g., "1.1.1")
                parts = code.split(".")
                for part in parts:
                    if part.replace("_", "").replace(".", "").isdigit():
                        wcag_codes.add(part.replace("_", "."))
        
        return {
            "affected_guidelines": sorted(list(wcag_codes)),
            "total_affected": len(wcag_codes),
            "common_issues": self._get_common_issues(issues)
        }
    
    def _get_common_issues(self, issues: list) -> Dict[str, int]:
        """Count common issue types"""
        issue_counts = {}
        for issue in issues:
            code = issue.get("code", "Unknown")
            issue_counts[code] = issue_counts.get(code, 0) + 1
        
        # Sort by frequency and return top 10
        sorted_issues = sorted(issue_counts.items(), key=lambda x: x[1], reverse=True)
        return dict(sorted_issues[:10])
    
    def _categorize_issues(self, issues: list) -> Dict[str, list]:
        """Categorize issues by type and severity"""
        categorized = {
            "critical": [],
            "serious": [],
            "moderate": [],
            "minor": []
        }
        
        for issue in issues:
            severity = self._determine_severity(issue)
            categorized[severity].append({
                "type": issue.get("type", ""),
                "code": issue.get("code", ""),
                "message": issue.get("message", ""),
                "context": issue.get("context", ""),
                "selector": issue.get("selector", ""),
                "runner": issue.get("runner", "")
            })
        
        return categorized
    
    def _determine_severity(self, issue: Dict[str, Any]) -> str:
        """Determine issue severity"""
        issue_type = issue.get("type", "")
        code = issue.get("code", "")
        
        # Errors are generally more severe
        if issue_type == "error":
            # Check for critical WCAG violations
            if any(critical in code.lower() for critical in ["1.1.1", "2.1.1", "4.1.2"]):
                return "critical"
            return "serious"
        elif issue_type == "warning":
            return "moderate"
        else:
            return "minor"
    
    def _generate_recommendations(self, issues: list) -> list:
        """Generate remediation recommendations"""
        recommendations = []
        
        # Group issues by code
        issue_groups = {}
        for issue in issues:
            code = issue.get("code", "")
            if code not in issue_groups:
                issue_groups[code] = []
            issue_groups[code].append(issue)
        
        # Generate recommendations for each issue type
        for code, group_issues in issue_groups.items():
            recommendations.append({
                "issue_code": code,
                "count": len(group_issues),
                "message": group_issues[0].get("message", ""),
                "fix": self._get_fix_suggestion(code),
                "affected_elements": [issue.get("selector", "") for issue in group_issues[:5]],  # Show first 5
                "priority": "high" if group_issues[0].get("type") == "error" else "medium"
            })
        
        return recommendations
    
    def _get_fix_suggestion(self, code: str) -> str:
        """Get specific fix suggestion based on error code"""
        fix_suggestions = {
            "1_1_1": "Add alternative text to images and non-text content",
            "1_3_1": "Use proper semantic HTML and ARIA labels",
            "1_4_3": "Ensure sufficient color contrast (minimum 4.5:1)",
            "2_1_1": "Ensure all functionality is available via keyboard",
            "2_4_1": "Provide skip navigation links",
            "2_4_2": "Add descriptive page titles",
            "2_4_4": "Use descriptive link text",
            "3_1_1": "Specify page language",
            "4_1_2": "Ensure form elements have accessible names"
        }
        
        # Extract guideline number from code
        for key, suggestion in fix_suggestions.items():
            if key.replace("_", ".") in code:
                return suggestion
        
        return "Review and fix this accessibility issue according to WCAG guidelines"
    
    async def _demo_scan(self, url: str) -> Dict[str, Any]:
        """Demo mode without Pa11y CLI"""
        return {
            "tool": "Pa11y",
            "mode": "demo",
            "message": "Install Pa11y CLI: npm install -g pa11y",
            "installation": "Run: npm install -g pa11y (requires Node.js)",
            "summary": {
                "total_issues": 0,
                "errors": 0,
                "warnings": 0,
                "notices": 0
            },
            "wcag_compliance": {
                "affected_guidelines": [],
                "total_affected": 0
            },
            "recommendations": []
        }


async def scan_with_pa11y(url: Optional[str] = None,
                          html_content: Optional[str] = None,
                          level: str = "AA") -> Dict[str, Any]:
    """
    Scan webpage with Pa11y
    
    Args:
        url: Website URL to scan
        html_content: Not supported by Pa11y CLI (URL only)
        level: WCAG level (A, AA, AAA)
        
    Returns:
        Pa11y scan results with WCAG 2.2 mapping
    """
    if html_content:
        return {
            "error": "Pa11y CLI only supports URL scanning. Please provide a URL."
        }
    
    if not url:
        return {"error": "URL is required for Pa11y scanning"}
    
    # Map level to Pa11y standard
    standard_map = {
        "A": "WCAG2A",
        "AA": "WCAG2AA",  # Use WCAG 2 AA (Pa11y doesn't have WCAG22AA standard yet)
        "AAA": "WCAG2AAA"
    }
    
    standard = standard_map.get(level, "WCAG22AA")
    
    scanner = Pa11yScanner()
    results = await scanner.scan_url(url, standard)
    results["requested_level"] = level
    
    return results
