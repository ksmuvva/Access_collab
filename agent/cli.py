"""
Interactive CLI for Accessibility Agent
"""

import asyncio
import sys
import os
import logging
from pathlib import Path

from rich.console import Console
from rich.prompt import Prompt
from rich.panel import Panel
from rich.text import Text

from .cli_agent import AccessibilityAgent
from .config import config
from .formatters import format_loading, format_success, format_error

# Set UTF-8 encoding for Windows
if sys.platform == 'win32':
    import io
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8', errors='replace')

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('accessibility_agent.log', encoding='utf-8'),
        logging.StreamHandler(sys.stdout)
    ]
)
logger = logging.getLogger(__name__)

# Rich console for pretty output
console = Console(force_terminal=True, legacy_windows=False)


def print_banner():
    """Print welcome banner"""
    banner = """
╔══════════════════════════════════════════════════════════════════╗
║                                                                  ║
║         🌐 Accessibility CLI Agent                               ║
║         WCAG 2.2 Compliance Testing                              ║
║                                                                  ║
╚══════════════════════════════════════════════════════════════════╝

Powered by:
  • MCP (Model Context Protocol)
  • Claude AI
  • axe-core

Type 'help' for usage information or 'exit' to quit.
"""
    console.print(banner, style="bold cyan")


def print_example_prompts():
    """Print example prompts"""
    examples = """
💡 EXAMPLE PROMPTS:

  • Check accessibility for https://example.com
  • Scan https://mysite.com for keyboard issues
  • Generate a WCAG AA report for https://example.com
  • Check color contrast on https://mysite.com
  • Test text alternatives for https://example.com

📝 SPECIAL COMMANDS:

  • help   - Show detailed help
  • tools  - List available tools
  • exit   - Exit the agent
"""
    console.print(examples, style="dim")


async def run_cli():
    """Run the interactive CLI"""
    agent = None

    try:
        # Print banner
        print_banner()

        # Initialize agent
        console.print("\n🔧 Initializing agent...", style="yellow")

        agent = AccessibilityAgent()
        await agent.initialize()

        console.print("✅ Agent ready!\n", style="green bold")

        # Show example prompts
        print_example_prompts()

        # Main loop
        while True:
            try:
                # Get user input
                user_input = Prompt.ask("\n[bold cyan]>[/bold cyan]", console=console)

                if not user_input.strip():
                    continue

                # Handle special commands
                command = user_input.strip().lower()

                if command in ['exit', 'quit', 'q']:
                    console.print("\n👋 Goodbye!", style="bold green")
                    break

                elif command == 'help':
                    console.print(agent.get_help())
                    continue

                elif command == 'tools':
                    console.print(agent.list_tools())
                    continue

                elif command == 'clear':
                    console.clear()
                    print_banner()
                    continue

                # Process prompt
                console.print("\n🔍 Analyzing request...", style="yellow")

                response = await agent.process_prompt(user_input)

                # Display response
                console.print(response)

            except KeyboardInterrupt:
                console.print("\n\n⚠️  Interrupted by user", style="yellow")
                confirm = Prompt.ask(
                    "Do you want to exit? (y/n)",
                    choices=["y", "n"],
                    default="n"
                )
                if confirm.lower() == 'y':
                    break

            except Exception as e:
                logger.error(f"Error in CLI loop: {e}", exc_info=True)
                console.print(f"\n❌ Error: {str(e)}", style="bold red")
                console.print("Please try again or type 'help' for assistance.\n", style="dim")

    except KeyboardInterrupt:
        console.print("\n\n⚠️  Startup interrupted", style="yellow")

    except Exception as e:
        logger.error(f"Fatal error: {e}", exc_info=True)
        console.print(f"\n❌ Fatal error: {str(e)}", style="bold red")
        return 1

    finally:
        # Cleanup
        if agent:
            console.print("\n🔧 Shutting down...", style="yellow")
            await agent.shutdown()

    return 0


def main():
    """Main entry point"""
    try:
        # Check configuration
        if not config.validate():
            console.print("❌ Configuration error: ANTHROPIC_API_KEY not found", style="bold red")
            console.print("\nPlease set ANTHROPIC_API_KEY in your .env file:", style="yellow")
            console.print("  ANTHROPIC_API_KEY=your_api_key_here\n")
            return 1

        # Run CLI
        exit_code = asyncio.run(run_cli())
        return exit_code

    except Exception as e:
        logger.error(f"Startup error: {e}", exc_info=True)
        console.print(f"\n❌ Startup error: {str(e)}", style="bold red")
        return 1


if __name__ == "__main__":
    sys.exit(main())
