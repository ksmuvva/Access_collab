"""
WAVE (Web Accessibility Evaluation Tool) Scanner
WAVE API integration for comprehensive accessibility testing

Tool Purpose: WAVE by WebAIM provides detailed accessibility analysis
- Identifies WCAG 2.2 errors, alerts, features, structural elements, and contrast errors
- Visual feedback on accessibility issues
- Comprehensive WCAG guideline mapping

Official Website: https://wave.webaim.org/
API Documentation: https://wave.webaim.org/api/
"""

import asyncio
import logging
import json
from typing import Dict, Any, Optional
import aiohttp

logger = logging.getLogger(__name__)


class WAVEScanner:
    """WAVE Accessibility Evaluation Tool integration"""
    
    # WAVE API requires an API key (free tier available)
    WAVE_API_URL = "https://wave.webaim.org/api/request"
    
    def __init__(self, api_key: Optional[str] = None):
        """
        Initialize WAVE Scanner
        
        Args:
            api_key: WAVE API key (get from https://wave.webaim.org/api/)
        """
        self.api_key = api_key
        
    async def scan_url(self, url: str, report_type: str = "json") -> Dict[str, Any]:
        """
        Scan URL with WAVE
        
        Args:
            url: Website URL to scan
            report_type: Response format (json, html, xml)
            
        Returns:
            Dictionary with WAVE scan results
        """
        if not self.api_key:
            logger.warning("WAVE API key not configured, using demo mode")
            return await self._demo_scan(url)
        
        try:
            timeout = aiohttp.ClientTimeout(total=30)  # 30 second timeout
            async with aiohttp.ClientSession(timeout=timeout) as session:
                # WAVE API parameters
                params = {
                    "key": self.api_key,
                    "url": url
                    # Note: reporttype parameter is optional, defaults to json
                }
                
                async with session.get(self.WAVE_API_URL, params=params) as response:
                    if response.status == 200:
                        # Check content type
                        content_type = response.headers.get('Content-Type', '')
                        if 'application/json' in content_type:
                            data = await response.json()
                            return self._process_wave_results(data)
                        else:
                            # API might return HTML error page
                            text = await response.text()
                            logger.error(f"WAVE API returned non-JSON response: {text[:200]}")
                            return {
                                "error": "WAVE API returned invalid response format",
                                "mode": "demo",
                                "message": "API key may be invalid or API is unavailable"
                            }
                    else:
                        error_text = await response.text()
                        logger.error(f"WAVE API error: {error_text}")
                        return {"error": f"WAVE API returned status {response.status}"}
                        
        except Exception as e:
            logger.error(f"WAVE scan failed: {str(e)}")
            # Return demo mode result if API fails
            return await self._demo_scan(url)
    
    def _process_wave_results(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """Process WAVE API results into standardized format"""
        
        categories = data.get("categories", {})
        
        return {
            "tool": "WAVE",
            "summary": {
                "errors": categories.get("error", {}).get("count", 0),
                "alerts": categories.get("alert", {}).get("count", 0),
                "features": categories.get("feature", {}).get("count", 0),
                "structural_elements": categories.get("structure", {}).get("count", 0),
                "contrast_errors": categories.get("contrast", {}).get("count", 0)
            },
            "wcag_compliance": self._map_to_wcag(data),
            "details": {
                "errors": categories.get("error", {}).get("items", {}),
                "alerts": categories.get("alert", {}).get("items", {}),
                "features": categories.get("feature", {}).get("items", {}),
                "structure": categories.get("structure", {}).get("items", {})
            },
            "recommendations": self._generate_recommendations(categories)
        }
    
    def _map_to_wcag(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """Map WAVE results to WCAG 2.2 guidelines"""
        return {
            "level_a": self._count_by_level(data, "A"),
            "level_aa": self._count_by_level(data, "AA"),
            "level_aaa": self._count_by_level(data, "AAA"),
            "guidelines": [
                "1.1.1 Non-text Content",
                "1.3.1 Info and Relationships",
                "1.4.3 Contrast (Minimum)",
                "2.1.1 Keyboard",
                "2.4.1 Bypass Blocks",
                "2.4.4 Link Purpose",
                "3.1.1 Language of Page",
                "4.1.2 Name, Role, Value"
            ]
        }
    
    def _count_by_level(self, data: Dict[str, Any], level: str) -> int:
        """Count violations by WCAG level"""
        # WAVE provides WCAG level mapping in error details
        count = 0
        categories = data.get("categories", {})
        for category in categories.values():
            items = category.get("items", {})
            for item in items.values():
                if item.get("wcag", "").startswith(level):
                    count += item.get("count", 0)
        return count
    
    def _generate_recommendations(self, categories: Dict[str, Any]) -> list:
        """Generate remediation recommendations"""
        recommendations = []
        
        errors = categories.get("error", {}).get("items", {})
        for error_type, error_data in errors.items():
            recommendations.append({
                "type": "error",
                "issue": error_type,
                "count": error_data.get("count", 0),
                "description": error_data.get("description", ""),
                "wcag": error_data.get("wcag", ""),
                "severity": "critical"
            })
        
        alerts = categories.get("alert", {}).get("items", {})
        for alert_type, alert_data in alerts.items():
            recommendations.append({
                "type": "alert",
                "issue": alert_type,
                "count": alert_data.get("count", 0),
                "description": alert_data.get("description", ""),
                "wcag": alert_data.get("wcag", ""),
                "severity": "moderate"
            })
        
        return recommendations
    
    async def _demo_scan(self, url: str) -> Dict[str, Any]:
        """Demo mode without API key - simulated results"""
        return {
            "tool": "WAVE",
            "mode": "demo",
            "message": "Configure WAVE_API_KEY for real scanning. Get free key at https://wave.webaim.org/api/",
            "summary": {
                "errors": 0,
                "alerts": 0,
                "features": 0,
                "structural_elements": 0,
                "contrast_errors": 0
            },
            "wcag_compliance": {
                "level_a": 0,
                "level_aa": 0,
                "level_aaa": 0,
                "guidelines": []
            },
            "recommendations": []
        }


async def scan_with_wave(url: Optional[str] = None, 
                         html_content: Optional[str] = None,
                         level: str = "AA",
                         api_key: Optional[str] = None) -> Dict[str, Any]:
    """
    Scan webpage with WAVE
    
    Args:
        url: Website URL to scan
        html_content: Not supported by WAVE API (URL only)
        level: WCAG level (A, AA, AAA)
        api_key: WAVE API key
        
    Returns:
        WAVE scan results with WCAG 2.2 mapping
    """
    if html_content:
        return {
            "error": "WAVE API only supports URL scanning, not HTML content. Please provide a URL."
        }
    
    if not url:
        return {"error": "URL is required for WAVE scanning"}
    
    scanner = WAVEScanner(api_key=api_key)
    results = await scanner.scan_url(url)
    results["requested_level"] = level
    
    return results
