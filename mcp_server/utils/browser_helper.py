"""
Browser automation helper for accessibility scanning
Using Playwright Async API for better reliability
"""

import os
import json
from typing import Optional, Dict, Any
from playwright.async_api import async_playwright, Browser, Page, Playwright


class BrowserHelper:
    """Helper class for browser automation using Playwright Async API"""

    def __init__(self, headless: bool = True):
        self.headless = headless
        self.playwright: Optional[Playwright] = None
        self.browser: Optional[Browser] = None
        self.page: Optional[Page] = None

    def __enter__(self):
        """Context manager entry - not supported for async"""
        raise RuntimeError("Use async with instead")

    def __exit__(self, exc_type, exc_val, exc_tb):
        """Context manager exit - not supported for async"""
        raise RuntimeError("Use async with instead")
    
    async def __aenter__(self):
        """Async context manager entry"""
        await self.start()
        return self

    async def __aexit__(self, exc_type, exc_val, exc_tb):
        """Async context manager exit"""
        await self.stop()

    async def start(self):
        """Initialize Playwright browser"""
        import logging
        logger = logging.getLogger(__name__)
        logger.info("Starting Playwright browser...")
        
        try:
            self.playwright = await async_playwright().start()
            logger.info("Playwright started")
            
            # Launch Chromium browser
            self.browser = await self.playwright.chromium.launch(
                headless=self.headless,
                args=['--no-sandbox', '--disable-dev-shm-usage']
            )
            logger.info(f"Browser launched (headless={self.headless})")
            
            # Create a new page
            self.page = await self.browser.new_page()
            logger.info("Browser page created successfully")
        except Exception as e:
            logger.error(f"Failed to start browser: {type(e).__name__}: {str(e)}")
            raise

    async def stop(self):
        """Close browser"""
        if self.page:
            await self.page.close()
            self.page = None
        if self.browser:
            await self.browser.close()
            self.browser = None
        if self.playwright:
            await self.playwright.stop()
            self.playwright = None

    async def load_url(self, url: str):
        """Load a URL in the browser"""
        import logging
        logger = logging.getLogger(__name__)
        
        if not self.page:
            raise RuntimeError("Browser not started")
        
        logger.info(f"Loading URL: {url}")
        try:
            await self.page.goto(url, timeout=30000, wait_until='domcontentloaded')
            logger.info(f"Successfully loaded URL: {url}")
            page_title = await self.page.title()
            logger.info(f"Page title: {page_title}")
        except Exception as e:
            logger.error(f"Failed to load URL {url}: {type(e).__name__}: {str(e)}")
            raise

    async def load_html(self, html_content: str):
        """Load HTML content directly"""
        if not self.page:
            raise RuntimeError("Browser not started")
        await self.page.set_content(html_content)

    async def run_axe(self, context: Optional[Dict] = None, options: Optional[Dict] = None) -> Dict[str, Any]:
        """Run axe-core accessibility scan"""
        if not self.page:
            raise RuntimeError("Browser not started")

        # Inject axe-core from CDN and wait for it to load
        await self.page.add_script_tag(url="https://cdnjs.cloudflare.com/ajax/libs/axe-core/4.8.2/axe.min.js")
        
        # Build axe options
        axe_options = options or {}
        
        # Run axe
        results = await self.page.evaluate(f"""
            new Promise((resolve) => {{
                axe.run({json.dumps(axe_options)}).then(results => resolve(results));
            }})
        """)

        return results

    async def get_page_title(self) -> str:
        """Get page title"""
        if not self.page:
            raise RuntimeError("Browser not started")
        return await self.page.title()

    async def execute_script(self, script: str) -> Any:
        """Execute JavaScript in the browser"""
        if not self.page:
            raise RuntimeError("Browser not started")
        return await self.page.evaluate(script)


async def scan_with_axe(
    url: Optional[str] = None,
    html_content: Optional[str] = None,
    tags: Optional[list] = None,
    level: str = "AA"
) -> Dict[str, Any]:
    """
    Scan URL or HTML content with axe-core

    Args:
        url: URL to scan
        html_content: HTML content to scan
        tags: axe-core tags to filter rules (e.g., ['wcag2a', 'wcag2aa'])
        level: WCAG conformance level (A, AA, AAA)

    Returns:
        Dictionary containing axe-core results
    """
    if not url and not html_content:
        raise ValueError("Either url or html_content must be provided")

    # Map WCAG level to axe tags
    level_tags = {
        "A": ["wcag2a", "wcag21a", "wcag22a"],
        "AA": ["wcag2a", "wcag2aa", "wcag21a", "wcag21aa", "wcag22a", "wcag22aa"],
        "AAA": ["wcag2a", "wcag2aa", "wcag2aaa", "wcag21a", "wcag21aa", "wcag21aaa", "wcag22a", "wcag22aa", "wcag22aaa"]
    }

    if not tags:
        tags = level_tags.get(level, level_tags["AA"])

    headless = os.getenv("HEADLESS_BROWSER", "true").lower() == "true"

    async with BrowserHelper(headless=headless) as browser:
        # Load content
        if url:
            await browser.load_url(url)
        else:
            await browser.load_html(html_content)

        # Run axe scan
        options = {
            "runOnly": {
                "type": "tag",
                "values": tags
            }
        }

        results = await browser.run_axe(options=options)

        return results
