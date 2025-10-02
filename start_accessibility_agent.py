#!/usr/bin/env python3
"""
Startup script for Accessibility Testing Platform
Starts MCP server first, then CLI agent
"""

import sys
import os
import time
import subprocess
import signal
import threading
import logging
from pathlib import Path

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

class AccessibilityPlatform:
    """Main platform orchestrator"""
    
    def __init__(self):
        self.project_root = Path(__file__).parent
        self.mcp_server_process = None
        self.agent_process = None
        self.shutdown_event = threading.Event()
        
    def get_python_executable(self):
        """Get the Python executable, preferring virtual environment"""
        venv_python = self.project_root.parent / ".venv" / "Scripts" / "python.exe"
        if venv_python.exists():
            return str(venv_python)
        return sys.executable
    
    def start_mcp_server(self):
        """Start the MCP server in background"""
        logger.info("🚀 Starting MCP Server...")
        
        python_exe = self.get_python_executable()
        server_script = self.project_root / "mcp_server" / "run_server.py"
        
        try:
            # Start MCP server process
            self.mcp_server_process = subprocess.Popen(
                [python_exe, str(server_script)],
                cwd=str(self.project_root),
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                text=True,
                bufsize=1,
                universal_newlines=True
            )
            
            logger.info(f"✅ MCP Server started with PID: {self.mcp_server_process.pid}")
            return True
            
        except Exception as e:
            logger.error(f"❌ Failed to start MCP Server: {e}")
            return False
    
    def wait_for_mcp_server(self, timeout=30):
        """Wait for MCP server to be ready"""
        logger.info("⏳ Waiting for MCP Server to initialize...")
        
        start_time = time.time()
        while time.time() - start_time < timeout:
            if self.mcp_server_process and self.mcp_server_process.poll() is not None:
                logger.error("❌ MCP Server process terminated unexpectedly")
                return False
            
            # Check if server is responsive by attempting to read output
            time.sleep(2)
            
            if time.time() - start_time > 5:  # Give it 5 seconds to start
                logger.info("✅ MCP Server should be ready")
                return True
        
        logger.error("❌ Timeout waiting for MCP Server")
        return False
    
    def start_agent(self):
        """Start the CLI agent"""
        logger.info("🤖 Starting CLI Agent...")
        
        python_exe = self.get_python_executable()
        agent_script = self.project_root / "run_agent.py"
        
        try:
            # Start agent process
            self.agent_process = subprocess.Popen(
                [python_exe, str(agent_script)],
                cwd=str(self.project_root)
            )
            
            logger.info(f"✅ CLI Agent started with PID: {self.agent_process.pid}")
            return True
            
        except Exception as e:
            logger.error(f"❌ Failed to start CLI Agent: {e}")
            return False
    
    def setup_signal_handlers(self):
        """Setup signal handlers for graceful shutdown"""
        def signal_handler(signum, frame):
            logger.info(f"\n🛑 Received signal {signum}, shutting down gracefully...")
            self.shutdown()
        
        signal.signal(signal.SIGINT, signal_handler)
        signal.signal(signal.SIGTERM, signal_handler)
    
    def shutdown(self):
        """Gracefully shutdown all processes"""
        logger.info("🔄 Shutting down Accessibility Platform...")
        
        # Terminate agent first
        if self.agent_process:
            logger.info("🛑 Stopping CLI Agent...")
            try:
                self.agent_process.terminate()
                self.agent_process.wait(timeout=5)
                logger.info("✅ CLI Agent stopped")
            except subprocess.TimeoutExpired:
                logger.warning("⚠️  Force killing CLI Agent...")
                self.agent_process.kill()
            except Exception as e:
                logger.error(f"❌ Error stopping CLI Agent: {e}")
        
        # Terminate MCP server
        if self.mcp_server_process:
            logger.info("🛑 Stopping MCP Server...")
            try:
                self.mcp_server_process.terminate()
                self.mcp_server_process.wait(timeout=5)
                logger.info("✅ MCP Server stopped")
            except subprocess.TimeoutExpired:
                logger.warning("⚠️  Force killing MCP Server...")
                self.mcp_server_process.kill()
            except Exception as e:
                logger.error(f"❌ Error stopping MCP Server: {e}")
        
        self.shutdown_event.set()
        logger.info("✅ Platform shutdown complete")
    
    def monitor_processes(self):
        """Monitor processes and restart if needed"""
        while not self.shutdown_event.is_set():
            time.sleep(1)
            
            # Check MCP server
            if self.mcp_server_process and self.mcp_server_process.poll() is not None:
                logger.error("❌ MCP Server process died unexpectedly")
                self.shutdown()
                return
            
            # Check agent
            if self.agent_process and self.agent_process.poll() is not None:
                logger.info("ℹ️  CLI Agent process ended")
                self.shutdown()
                return
    
    def run(self):
        """Main run method"""
        print("=" * 70)
        print("🌐 Accessibility Testing Platform")
        print("WCAG 2.2 Compliance Checker with AI Agent")
        print("=" * 70)
        print()
        
        # Setup signal handlers
        self.setup_signal_handlers()
        
        try:
            # Start MCP Server
            if not self.start_mcp_server():
                return 1
            
            # Wait for MCP Server to be ready
            if not self.wait_for_mcp_server():
                self.shutdown()
                return 1
            
            # Start CLI Agent
            if not self.start_agent():
                self.shutdown()
                return 1
            
            print()
            print("🎉 Platform started successfully!")
            print("📋 Both MCP Server and CLI Agent are running")
            print("🔧 Use Ctrl+C to shutdown gracefully")
            print()
            
            # Monitor processes
            monitor_thread = threading.Thread(target=self.monitor_processes)
            monitor_thread.daemon = True
            monitor_thread.start()
            
            # Wait for agent to finish
            if self.agent_process:
                self.agent_process.wait()
            
        except KeyboardInterrupt:
            logger.info("\n🛑 Keyboard interrupt received")
        except Exception as e:
            logger.error(f"❌ Unexpected error: {e}")
        finally:
            self.shutdown()
        
        return 0


def main():
    """Main entry point"""
    platform = AccessibilityPlatform()
    return platform.run()


if __name__ == "__main__":
    sys.exit(main())