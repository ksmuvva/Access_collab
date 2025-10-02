# Accessibility Testing Platform Startup Script
# Starts MCP server first, then CLI agent

param(
    [switch]$Verbose
)

# Set error action preference
$ErrorActionPreference = "Stop"

# Get script directory
$ScriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
$ProjectRoot = $ScriptDir

# Function to write colored output
function Write-ColorOutput {
    param(
        [string]$Message,
        [string]$Color = "White"
    )
    Write-Host $Message -ForegroundColor $Color
}

# Function to find Python executable
function Get-PythonExecutable {
    # Check for virtual environment first
    $VenvPython = Join-Path (Split-Path -Parent $ProjectRoot) ".venv\Scripts\python.exe"
    if (Test-Path $VenvPython) {
        return $VenvPython
    }
    
    # Fall back to system Python
    try {
        $SystemPython = (Get-Command python).Source
        return $SystemPython
    }
    catch {
        Write-ColorOutput "❌ Python not found in PATH" "Red"
        exit 1
    }
}

# Function to test if process is running
function Test-ProcessRunning {
    param([System.Diagnostics.Process]$Process)
    
    if ($null -eq $Process) { return $false }
    
    try {
        return !$Process.HasExited
    }
    catch {
        return $false
    }
}

# Function to cleanup processes
function Stop-Platform {
    Write-ColorOutput "`n🛑 Shutting down Accessibility Platform..." "Yellow"
    
    if ($script:AgentProcess -and (Test-ProcessRunning $script:AgentProcess)) {
        Write-ColorOutput "🛑 Stopping CLI Agent..." "Yellow"
        try {
            $script:AgentProcess.Kill()
            $script:AgentProcess.WaitForExit(5000)
            Write-ColorOutput "✅ CLI Agent stopped" "Green"
        }
        catch {
            Write-ColorOutput "⚠️  Error stopping CLI Agent: $_" "Yellow"
        }
    }
    
    if ($script:ServerProcess -and (Test-ProcessRunning $script:ServerProcess)) {
        Write-ColorOutput "🛑 Stopping MCP Server..." "Yellow"
        try {
            $script:ServerProcess.Kill()
            $script:ServerProcess.WaitForExit(5000)
            Write-ColorOutput "✅ MCP Server stopped" "Green"
        }
        catch {
            Write-ColorOutput "⚠️  Error stopping MCP Server: $_" "Yellow"
        }
    }
    
    Write-ColorOutput "✅ Platform shutdown complete" "Green"
}

# Register cleanup on script exit
$Script:ServerProcess = $null
$Script:AgentProcess = $null

try {
    # Header
    Write-ColorOutput "=" * 70 "Cyan"
    Write-ColorOutput "🌐 Accessibility Testing Platform" "Cyan"
    Write-ColorOutput "WCAG 2.2 Compliance Checker with AI Agent" "Cyan"
    Write-ColorOutput "=" * 70 "Cyan"
    Write-ColorOutput ""
    
    # Get Python executable
    $PythonExe = Get-PythonExecutable
    Write-ColorOutput "🐍 Using Python: $PythonExe" "Gray"
    Write-ColorOutput ""
    
    # Start MCP Server
    Write-ColorOutput "🚀 Starting MCP Server..." "Yellow"
    $ServerScript = Join-Path $ProjectRoot "mcp_server\run_server.py"
    
    if (!(Test-Path $ServerScript)) {
        Write-ColorOutput "❌ MCP Server script not found: $ServerScript" "Red"
        exit 1
    }
    
    $ServerStartInfo = New-Object System.Diagnostics.ProcessStartInfo
    $ServerStartInfo.FileName = $PythonExe
    $ServerStartInfo.Arguments = "`"$ServerScript`""
    $ServerStartInfo.WorkingDirectory = $ProjectRoot
    $ServerStartInfo.UseShellExecute = $false
    $ServerStartInfo.CreateNoWindow = $true
    $ServerStartInfo.RedirectStandardOutput = $true
    $ServerStartInfo.RedirectStandardError = $true
    
    $script:ServerProcess = [System.Diagnostics.Process]::Start($ServerStartInfo)
    
    if ($script:ServerProcess) {
        Write-ColorOutput "✅ MCP Server started with PID: $($script:ServerProcess.Id)" "Green"
    } else {
        Write-ColorOutput "❌ Failed to start MCP Server" "Red"
        exit 1
    }
    
    # Wait for MCP Server to initialize
    Write-ColorOutput "⏳ Waiting for MCP Server to initialize..." "Yellow"
    Start-Sleep -Seconds 5
    
    if (!(Test-ProcessRunning $script:ServerProcess)) {
        Write-ColorOutput "❌ MCP Server process terminated unexpectedly" "Red"
        exit 1
    }
    
    Write-ColorOutput "✅ MCP Server should be ready" "Green"
    
    # Start CLI Agent
    Write-ColorOutput "🤖 Starting CLI Agent..." "Yellow"
    $AgentScript = Join-Path $ProjectRoot "run_agent.py"
    
    if (!(Test-Path $AgentScript)) {
        Write-ColorOutput "❌ CLI Agent script not found: $AgentScript" "Red"
        Stop-Platform
        exit 1
    }
    
    $AgentStartInfo = New-Object System.Diagnostics.ProcessStartInfo
    $AgentStartInfo.FileName = $PythonExe
    $AgentStartInfo.Arguments = "`"$AgentScript`""
    $AgentStartInfo.WorkingDirectory = $ProjectRoot
    $AgentStartInfo.UseShellExecute = $false
    
    $script:AgentProcess = [System.Diagnostics.Process]::Start($AgentStartInfo)
    
    if ($script:AgentProcess) {
        Write-ColorOutput "✅ CLI Agent started with PID: $($script:AgentProcess.Id)" "Green"
    } else {
        Write-ColorOutput "❌ Failed to start CLI Agent" "Red"
        Stop-Platform
        exit 1
    }
    
    # Success message
    Write-ColorOutput ""
    Write-ColorOutput "🎉 Platform started successfully!" "Green"
    Write-ColorOutput "📋 Both MCP Server and CLI Agent are running" "Green"
    Write-ColorOutput "🔧 Use Ctrl+C to shutdown gracefully" "Yellow"
    Write-ColorOutput ""
    
    # Wait for agent to finish or user interrupt
    Write-ColorOutput "💬 CLI Agent is now running. Interact with it in the new window." "Cyan"
    Write-ColorOutput "🔄 Monitoring processes... Press Ctrl+C to stop platform." "Gray"
    
    # Monitor processes
    while ($true) {
        Start-Sleep -Seconds 2
        
        # Check if MCP server is still running
        if (!(Test-ProcessRunning $script:ServerProcess)) {
            Write-ColorOutput "`n❌ MCP Server process died unexpectedly" "Red"
            break
        }
        
        # Check if agent is still running
        if (!(Test-ProcessRunning $script:AgentProcess)) {
            Write-ColorOutput "`nℹ️  CLI Agent process ended" "Blue"
            break
        }
    }
}
catch {
    Write-ColorOutput "`n❌ Error: $_" "Red"
    if ($Verbose) {
        Write-ColorOutput $_.ScriptStackTrace "Red"
    }
}
finally {
    Stop-Platform
}