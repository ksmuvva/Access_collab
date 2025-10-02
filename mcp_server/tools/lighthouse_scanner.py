"""
Lighthouse (by Google) Scanner
Integration with Google Lighthouse for performance and accessibility auditing

Tool Purpose: Lighthouse provides comprehensive website quality audits
- Accessibility score (0-100)
- Performance metrics
- SEO analysis
- Best practices
- PWA compliance

Official Website: https://developers.google.com/web/tools/lighthouse
Documentation: https://github.com/GoogleChrome/lighthouse
"""

import asyncio
import logging
import json
import tempfile
from typing import Dict, Any, Optional
from pathlib import Path

logger = logging.getLogger(__name__)


class LighthouseScanner:
    """Google Lighthouse integration for accessibility auditing"""
    
    def __init__(self):
        """Initialize Lighthouse Scanner"""
        self.lighthouse_cmd = "lighthouse"  # Default command
        self.lighthouse_installed = self._check_lighthouse_installation()
    
    def _check_lighthouse_installation(self) -> bool:
        """Check if Lighthouse CLI is installed"""
        import shutil
        import os
        import platform
        
        # First try standard path lookup
        lighthouse_path = shutil.which("lighthouse")
        if lighthouse_path:
            return True
        
        # On Windows, check npm global directory
        if platform.system() == "Windows":
            npm_global = os.path.join(os.environ.get("APPDATA", ""), "npm", "lighthouse.cmd")
            if os.path.exists(npm_global):
                # Store the path for later use
                self.lighthouse_cmd = npm_global
                return True
        
        return False
    
    async def scan_url(self, url: str, categories: list = None) -> Dict[str, Any]:
        """
        Scan URL with Lighthouse
        
        Args:
            url: Website URL to scan
            categories: List of categories to audit (accessibility, performance, seo, best-practices, pwa)
            
        Returns:
            Lighthouse audit results
        """
        if not self.lighthouse_installed:
            logger.warning("Lighthouse CLI not installed, using demo mode")
            return await self._demo_scan(url)
        
        if categories is None:
            categories = ["accessibility"]
        
        try:
            # Create temporary file for results
            with tempfile.NamedTemporaryFile(mode='w', suffix='.json', delete=False) as f:
                output_file = f.name
            
            # Build Lighthouse command
            category_flags = " ".join([f"--only-categories={cat}" for cat in categories])
            command = f'"{self.lighthouse_cmd}" {url} --output=json --output-path={output_file} {category_flags} --chrome-flags="--headless" --quiet'
            
            # Run Lighthouse with timeout
            process = await asyncio.create_subprocess_shell(
                command,
                stdout=asyncio.subprocess.PIPE,
                stderr=asyncio.subprocess.PIPE
            )
            
            try:
                stdout, stderr = await asyncio.wait_for(
                    process.communicate(),
                    timeout=45.0  # 45 second timeout
                )
            except asyncio.TimeoutError:
                process.kill()
                logger.error("Lighthouse scan timed out after 45 seconds")
                return await self._demo_scan(url)
            
            if process.returncode == 0:
                # Read results
                with open(output_file, 'r') as f:
                    data = json.load(f)
                
                # Clean up temp file
                Path(output_file).unlink(missing_ok=True)
                
                return self._process_lighthouse_results(data)
            else:
                error_msg = stderr.decode() if stderr else "Unknown error"
                logger.error(f"Lighthouse scan failed: {error_msg}")
                return {"error": error_msg}
                
        except Exception as e:
            logger.error(f"Lighthouse scan failed: {str(e)}")
            return {"error": str(e)}
    
    def _process_lighthouse_results(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """Process Lighthouse results into standardized format"""
        
        accessibility = data.get("categories", {}).get("accessibility", {})
        audits = data.get("audits", {})
        
        # Extract accessibility-specific audits
        accessibility_audits = self._extract_accessibility_audits(audits)
        
        return {
            "tool": "Lighthouse",
            "summary": {
                "score": accessibility.get("score", 0) * 100,  # Convert to 0-100
                "total_audits": len(accessibility_audits),
                "passed": sum(1 for a in accessibility_audits if a.get("score") == 1),
                "failed": sum(1 for a in accessibility_audits if a.get("score") is not None and a.get("score") < 1),
                "not_applicable": sum(1 for a in accessibility_audits if a.get("scoreDisplayMode") == "notApplicable")
            },
            "wcag_compliance": self._map_to_wcag(accessibility_audits),
            "audits": accessibility_audits,
            "recommendations": self._generate_recommendations(accessibility_audits),
            "performance": {
                "first_contentful_paint": audits.get("first-contentful-paint", {}).get("displayValue", "N/A"),
                "speed_index": audits.get("speed-index", {}).get("displayValue", "N/A"),
                "time_to_interactive": audits.get("interactive", {}).get("displayValue", "N/A")
            }
        }
    
    def _extract_accessibility_audits(self, audits: Dict[str, Any]) -> list:
        """Extract accessibility-specific audits"""
        accessibility_audit_ids = [
            "accesskeys", "aria-allowed-attr", "aria-command-name", "aria-hidden-body",
            "aria-hidden-focus", "aria-input-field-name", "aria-meter-name", "aria-progressbar-name",
            "aria-required-attr", "aria-required-children", "aria-required-parent", "aria-roles",
            "aria-toggle-field-name", "aria-tooltip-name", "aria-treeitem-name", "aria-valid-attr-value",
            "aria-valid-attr", "button-name", "bypass", "color-contrast", "definition-list",
            "dlitem", "document-title", "duplicate-id-active", "duplicate-id-aria", "form-field-multiple-labels",
            "frame-title", "heading-order", "html-has-lang", "html-lang-valid", "image-alt",
            "input-image-alt", "label", "link-name", "list", "listitem", "meta-refresh",
            "meta-viewport", "object-alt", "tabindex", "table-duplicate-name", "td-headers-attr",
            "th-has-data-cells", "valid-lang", "video-caption"
        ]
        
        result = []
        for audit_id in accessibility_audit_ids:
            if audit_id in audits:
                audit = audits[audit_id]
                result.append({
                    "id": audit_id,
                    "title": audit.get("title", ""),
                    "description": audit.get("description", ""),
                    "score": audit.get("score", 0),
                    "scoreDisplayMode": audit.get("scoreDisplayMode", ""),
                    "details": audit.get("details", {})
                })
        
        return result
    
    def _map_to_wcag(self, audits: list) -> Dict[str, Any]:
        """Map Lighthouse audits to WCAG 2.2 guidelines"""
        wcag_mapping = {
            "image-alt": ["1.1.1"],
            "button-name": ["4.1.2"],
            "link-name": ["2.4.4", "4.1.2"],
            "label": ["1.3.1", "4.1.2"],
            "color-contrast": ["1.4.3"],
            "html-has-lang": ["3.1.1"],
            "document-title": ["2.4.2"],
            "bypass": ["2.4.1"],
            "heading-order": ["1.3.1", "2.4.6"],
            "frame-title": ["2.4.1", "4.1.2"],
            "aria-valid-attr": ["4.1.2"],
            "aria-required-attr": ["4.1.2"],
            "aria-roles": ["4.1.2"]
        }
        
        failed_guidelines = set()
        for audit in audits:
            score = audit.get("score")
            if score is not None and score < 1:
                guidelines = wcag_mapping.get(audit["id"], [])
                failed_guidelines.update(guidelines)
        
        return {
            "failed_guidelines": sorted(list(failed_guidelines)),
            "total_failed": len(failed_guidelines),
            "level_a_issues": sum(1 for g in failed_guidelines if g in ["1.1.1", "2.4.1", "3.1.1", "4.1.2"]),
            "level_aa_issues": sum(1 for g in failed_guidelines if g in ["1.4.3", "2.4.2", "2.4.4"])
        }
    
    def _generate_recommendations(self, audits: list) -> list:
        """Generate remediation recommendations"""
        recommendations = []
        
        for audit in audits:
            score = audit.get("score")
            if score is not None and score < 1 and audit.get("scoreDisplayMode") != "notApplicable":
                recommendations.append({
                    "audit": audit["title"],
                    "description": audit["description"],
                    "impact": "critical" if score == 0 else "moderate",
                    "fix": self._get_fix_suggestion(audit["id"])
                })
        
        return recommendations
    
    def _get_fix_suggestion(self, audit_id: str) -> str:
        """Get specific fix suggestion for audit"""
        fixes = {
            "image-alt": "Add descriptive alt text to all images",
            "button-name": "Ensure all buttons have accessible names",
            "link-name": "Provide descriptive text for all links",
            "label": "Associate form inputs with labels",
            "color-contrast": "Increase color contrast to meet WCAG AA standards (4.5:1 for normal text)",
            "html-has-lang": "Add lang attribute to <html> element",
            "document-title": "Provide a descriptive page title",
            "bypass": "Add skip navigation links",
            "heading-order": "Use proper heading hierarchy (h1, h2, h3...)"
        }
        return fixes.get(audit_id, "Review and fix this accessibility issue")
    
    async def _demo_scan(self, url: str) -> Dict[str, Any]:
        """Demo mode without Lighthouse CLI"""
        return {
            "tool": "Lighthouse",
            "mode": "demo",
            "message": "Install Lighthouse CLI: npm install -g lighthouse",
            "installation": "Run: npm install -g lighthouse (requires Node.js)",
            "summary": {
                "score": 0,
                "total_audits": 0,
                "passed": 0,
                "failed": 0,
                "not_applicable": 0
            },
            "wcag_compliance": {
                "failed_guidelines": [],
                "total_failed": 0
            },
            "recommendations": []
        }


async def scan_with_lighthouse(url: Optional[str] = None,
                                html_content: Optional[str] = None,
                                level: str = "AA",
                                categories: list = None) -> Dict[str, Any]:
    """
    Scan webpage with Lighthouse
    
    Args:
        url: Website URL to scan
        html_content: Not supported by Lighthouse (URL only)
        level: WCAG level (A, AA, AAA)
        categories: Audit categories (default: accessibility only)
        
    Returns:
        Lighthouse audit results with WCAG 2.2 mapping
    """
    if html_content:
        return {
            "error": "Lighthouse only supports URL scanning, not HTML content. Please provide a URL."
        }
    
    if not url:
        return {"error": "URL is required for Lighthouse scanning"}
    
    if categories is None:
        categories = ["accessibility"]
    
    scanner = LighthouseScanner()
    results = await scanner.scan_url(url, categories)
    results["requested_level"] = level
    
    return results
