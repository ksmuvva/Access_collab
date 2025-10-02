# Accessibility Testing Platform - Startup Scripts

This directory contains several startup scripts that will automatically start the MCP server first, wait for it to initialize, and then start the CLI agent.

## Available Startup Options

### 1. Python Script (Recommended)
```bash
python start_accessibility_agent.py
```
- **Platform**: Cross-platform (Windows, macOS, Linux)
- **Features**: Full process monitoring, graceful shutdown, detailed logging
- **Best for**: Development and production use

### 2. PowerShell Script (Windows)
```powershell
.\start_accessibility_agent.ps1
```
- **Platform**: Windows with PowerShell
- **Features**: Colored output, process monitoring, automatic cleanup
- **Best for**: Windows users who prefer PowerShell

### 3. Batch File (Windows)
```cmd
start_accessibility_agent.bat
```
- **Platform**: Windows
- **Features**: Simple, double-click to run
- **Best for**: Quick startup on Windows

## What These Scripts Do

1. **🚀 Start MCP Server**
   - Launches the accessibility MCP server in the background
   - Waits for server initialization (5-10 seconds)
   - Verifies server is running properly

2. **🤖 Start CLI Agent**
   - Launches the AI-powered CLI agent
   - Connects to the MCP server automatically
   - Provides the interactive accessibility testing interface

3. **🔄 Process Monitoring**
   - Monitors both processes for unexpected termination
   - Automatically shuts down if either process fails
   - Provides graceful shutdown on Ctrl+C

4. **🛑 Cleanup**
   - Properly terminates both processes when stopping
   - Ensures no orphaned processes remain

## Prerequisites

- Python 3.8+ installed
- Virtual environment activated (recommended)
- All dependencies installed:
  ```bash
  pip install -r agent/requirements.txt
  pip install -r mcp_server/requirements.txt
  ```

## Usage

1. **Navigate to project directory:**
   ```bash
   cd "C:\Users\ksmuv\Downloads\AI agnets Access\accessibility-mcp-poc"
   ```

2. **Run any of the startup scripts:**
   ```bash
   # Option 1: Python (recommended)
   python start_accessibility_agent.py
   
   # Option 2: PowerShell (Windows)
   .\start_accessibility_agent.ps1
   
   # Option 3: Batch file (Windows)
   start_accessibility_agent.bat
   ```

3. **Wait for startup:**
   - MCP Server starts first (5-10 seconds)
   - CLI Agent starts and connects to server
   - Interactive prompt appears

4. **Start testing:**
   ```
   > Check accessibility for https://example.com
   > Scan keyboard navigation issues
   > Generate WCAG AA report
   ```

5. **Shutdown:**
   - Press `Ctrl+C` for graceful shutdown
   - Both processes will be terminated cleanly

## Troubleshooting

### "Python not found"
- Ensure Python is installed and in PATH
- Try using full path to Python executable
- Check if virtual environment is activated

### "MCP Server failed to start"
- Check that all dependencies are installed
- Verify the `mcp_server/run_server.py` file exists
- Check for port conflicts (default: stdio transport)

### "CLI Agent connection failed"
- Ensure MCP Server started successfully
- Check for firewall blocking connections
- Verify the `run_agent.py` file exists

### Virtual Environment Issues
The scripts automatically detect and use the virtual environment at:
```
../.venv/Scripts/python.exe
```

If you have the virtual environment in a different location, modify the scripts accordingly.

## Script Features

### Error Handling
- All scripts include comprehensive error handling
- Detailed error messages for troubleshooting
- Automatic cleanup on failures

### Process Management
- Background MCP server execution
- Foreground CLI agent for interaction
- Process monitoring and restart capabilities

### Logging
- Timestamped log messages
- Color-coded output (PowerShell version)
- Verbose debugging options

## Manual Startup (Alternative)

If the startup scripts don't work, you can start components manually:

1. **Start MCP Server:**
   ```bash
   cd mcp_server
   python run_server.py
   ```

2. **In another terminal, start CLI Agent:**
   ```bash
   python run_agent.py
   ```

## Integration

These startup scripts can be:
- Added to system startup (Windows)
- Used in CI/CD pipelines
- Integrated into development workflows
- Modified for custom deployment scenarios