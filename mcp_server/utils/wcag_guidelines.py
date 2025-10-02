"""
WCAG 2.2 Guidelines Reference
Maps accessibility issues to WCAG success criteria
"""

from typing import Dict, List
from dataclasses import dataclass


@dataclass
class WCAGGuideline:
    """WCAG 2.2 Success Criterion"""
    id: str
    level: str  # A, AA, or AAA
    title: str
    description: str
    principle: str  # Perceivable, Operable, Understandable, Robust


# WCAG 2.2 Guidelines Database
WCAG_GUIDELINES: Dict[str, WCAGGuideline] = {
    # Principle 1: Perceivable
    "1.1.1": WCAGGuideline(
        id="1.1.1",
        level="A",
        title="Non-text Content",
        description="All non-text content has a text alternative that serves the equivalent purpose",
        principle="Perceivable"
    ),
    "1.4.1": WCAGGuideline(
        id="1.4.1",
        level="A",
        title="Use of Color",
        description="Color is not used as the only visual means of conveying information",
        principle="Perceivable"
    ),
    "1.4.3": WCAGGuideline(
        id="1.4.3",
        level="AA",
        title="Contrast (Minimum)",
        description="Text has a contrast ratio of at least 4.5:1 (3:1 for large text)",
        principle="Perceivable"
    ),
    "1.4.4": WCAGGuideline(
        id="1.4.4",
        level="AA",
        title="Resize Text",
        description="Text can be resized up to 200% without loss of content or functionality",
        principle="Perceivable"
    ),
    "1.4.6": WCAGGuideline(
        id="1.4.6",
        level="AAA",
        title="Contrast (Enhanced)",
        description="Text has a contrast ratio of at least 7:1 (4.5:1 for large text)",
        principle="Perceivable"
    ),
    "1.4.11": WCAGGuideline(
        id="1.4.11",
        level="AA",
        title="Non-text Contrast",
        description="UI components and graphical objects have contrast ratio of at least 3:1",
        principle="Perceivable"
    ),

    # Principle 2: Operable
    "2.1.1": WCAGGuideline(
        id="2.1.1",
        level="A",
        title="Keyboard",
        description="All functionality is available from a keyboard",
        principle="Operable"
    ),
    "2.1.2": WCAGGuideline(
        id="2.1.2",
        level="A",
        title="No Keyboard Trap",
        description="Keyboard focus can move away from any component",
        principle="Operable"
    ),
    "2.1.4": WCAGGuideline(
        id="2.1.4",
        level="A",
        title="Character Key Shortcuts",
        description="Character key shortcuts can be turned off or remapped",
        principle="Operable"
    ),
    "2.4.1": WCAGGuideline(
        id="2.4.1",
        level="A",
        title="Bypass Blocks",
        description="A mechanism is available to bypass blocks of repeated content",
        principle="Operable"
    ),
    "2.4.2": WCAGGuideline(
        id="2.4.2",
        level="A",
        title="Page Titled",
        description="Web pages have descriptive titles",
        principle="Operable"
    ),
    "2.4.3": WCAGGuideline(
        id="2.4.3",
        level="A",
        title="Focus Order",
        description="Components receive focus in an order that preserves meaning",
        principle="Operable"
    ),
    "2.4.4": WCAGGuideline(
        id="2.4.4",
        level="A",
        title="Link Purpose (In Context)",
        description="The purpose of each link can be determined from link text or context",
        principle="Operable"
    ),
    "2.4.6": WCAGGuideline(
        id="2.4.6",
        level="AA",
        title="Headings and Labels",
        description="Headings and labels describe topic or purpose",
        principle="Operable"
    ),
    "2.4.7": WCAGGuideline(
        id="2.4.7",
        level="AA",
        title="Focus Visible",
        description="Keyboard focus indicator is visible",
        principle="Operable"
    ),
    "2.5.3": WCAGGuideline(
        id="2.5.3",
        level="A",
        title="Label in Name",
        description="For UI components with labels, the name contains the visible text",
        principle="Operable"
    ),

    # Principle 3: Understandable
    "3.1.1": WCAGGuideline(
        id="3.1.1",
        level="A",
        title="Language of Page",
        description="The default language of the page can be programmatically determined",
        principle="Understandable"
    ),
    "3.2.1": WCAGGuideline(
        id="3.2.1",
        level="A",
        title="On Focus",
        description="Receiving focus does not initiate a change of context",
        principle="Understandable"
    ),
    "3.2.2": WCAGGuideline(
        id="3.2.2",
        level="A",
        title="On Input",
        description="Changing settings does not automatically cause a change of context",
        principle="Understandable"
    ),
    "3.3.1": WCAGGuideline(
        id="3.3.1",
        level="A",
        title="Error Identification",
        description="Input errors are identified and described to the user in text",
        principle="Understandable"
    ),
    "3.3.2": WCAGGuideline(
        id="3.3.2",
        level="A",
        title="Labels or Instructions",
        description="Labels or instructions are provided when content requires user input",
        principle="Understandable"
    ),

    # Principle 4: Robust
    "4.1.1": WCAGGuideline(
        id="4.1.1",
        level="A",
        title="Parsing",
        description="Markup can be reliably interpreted by assistive technology",
        principle="Robust"
    ),
    "4.1.2": WCAGGuideline(
        id="4.1.2",
        level="A",
        title="Name, Role, Value",
        description="UI components have accessible name and role; states can be set programmatically",
        principle="Robust"
    ),
    "4.1.3": WCAGGuideline(
        id="4.1.3",
        level="AA",
        title="Status Messages",
        description="Status messages can be programmatically determined",
        principle="Robust"
    ),
}


def get_guideline(guideline_id: str) -> WCAGGuideline:
    """Get WCAG guideline by ID"""
    return WCAG_GUIDELINES.get(guideline_id)


def get_guidelines_by_level(level: str) -> List[WCAGGuideline]:
    """Get all guidelines for a specific conformance level"""
    level_order = {"A": 1, "AA": 2, "AAA": 3}
    target_level = level_order.get(level, 2)

    return [
        guideline for guideline in WCAG_GUIDELINES.values()
        if level_order.get(guideline.level, 0) <= target_level
    ]


def get_guidelines_by_principle(principle: str) -> List[WCAGGuideline]:
    """Get all guidelines for a specific principle"""
    return [
        guideline for guideline in WCAG_GUIDELINES.values()
        if guideline.principle.lower() == principle.lower()
    ]


# Axe-core rule ID to WCAG guideline mapping
AXE_RULE_TO_WCAG = {
    "image-alt": ["1.1.1"],
    "input-image-alt": ["1.1.1"],
    "area-alt": ["1.1.1"],
    "server-side-image-map": ["1.1.1"],
    "object-alt": ["1.1.1"],
    "button-name": ["4.1.2"],
    "link-name": ["4.1.2", "2.4.4"],
    "color-contrast": ["1.4.3"],
    "color-contrast-enhanced": ["1.4.6"],
    "link-in-text-block": ["1.4.1"],
    "meta-viewport": ["1.4.4"],
    "accesskeys": ["2.1.1"],
    "focus-order-semantics": ["2.4.3"],
    "tabindex": ["2.4.3"],
    "bypass": ["2.4.1"],
    "document-title": ["2.4.2"],
    "heading-order": ["2.4.6"],
    "label": ["3.3.2"],
    "label-title-only": ["3.3.2"],
    "duplicate-id": ["4.1.1"],
    "html-has-lang": ["3.1.1"],
    "html-lang-valid": ["3.1.1"],
    "valid-lang": ["3.1.1"],
}


def map_axe_rule_to_wcag(axe_rule_id: str) -> List[str]:
    """Map axe-core rule ID to WCAG guideline IDs"""
    return AXE_RULE_TO_WCAG.get(axe_rule_id, [])
