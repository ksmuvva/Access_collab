## Deployment & Production Readiness Guide

## Overview

This guide covers deploying the Accessibility MCP POC to various environments and preparing it for production use.

---

## Table of Contents

1. [Prerequisites](#prerequisites)
2. [Development Setup](#development-setup)
3. [Production Deployment](#production-deployment)
4. [CI/CD Integration](#cicd-integration)
5. [Docker Deployment](#docker-deployment)
6. [Performance Tuning](#performance-tuning)
7. [Monitoring & Logging](#monitoring--logging)
8. [Security Considerations](#security-considerations)
9. [Troubleshooting](#troubleshooting)

---

## Prerequisites

### System Requirements

**Minimum:**
- CPU: 2 cores
- RAM: 4GB
- Disk: 2GB free space
- OS: Windows 10+, macOS 10.15+, Ubuntu 20.04+

**Recommended:**
- CPU: 4+ cores
- RAM: 8GB
- Disk: 5GB free space
- Network: Stable internet connection

### Software Requirements

- Python 3.10 or higher
- Chrome/Chromium browser
- ChromeDriver (matching Chrome version)
- Git
- Anthropic API key

---

## Development Setup

### 1. Clone Repository

```bash
git clone https://github.com/your-org/accessibility-mcp-poc.git
cd accessibility-mcp-poc
```

### 2. Create Virtual Environment

```bash
# Create venv
python -m venv venv

# Activate
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate
```

### 3. Install Dependencies

```bash
# Install MCP server dependencies
pip install -r mcp_server/requirements.txt

# Install agent dependencies
pip install -r agent/requirements.txt
```

### 4. Configure Environment

```bash
# Copy template
cp .env.example .env

# Edit .env
ANTHROPIC_API_KEY=sk-ant-xxxxxxxxxxxxx
HEADLESS_BROWSER=true
BROWSER_TIMEOUT=30000
```

### 5. Verify Installation

```bash
# Run tests
python tests/test_tools.py
python tests/test_agent_integration.py
python tests/test_end_to_end.py
```

---

## Production Deployment

### Option 1: Direct Deployment

**Step 1: Prepare Server**

```bash
# Update system
sudo apt update && sudo apt upgrade -y

# Install Python
sudo apt install python3.10 python3.10-venv python3-pip -y

# Install Chrome
wget https://dl.google.com/linux/direct/google-chrome-stable_current_amd64.deb
sudo dpkg -i google-chrome-stable_current_amd64.deb
sudo apt-get install -f -y

# Install ChromeDriver
sudo apt install chromium-chromedriver -y
```

**Step 2: Deploy Application**

```bash
# Create app directory
sudo mkdir -p /opt/accessibility-mcp
cd /opt/accessibility-mcp

# Clone or copy files
git clone https://github.com/your-org/accessibility-mcp-poc.git .

# Install dependencies
python3 -m venv venv
source venv/bin/activate
pip install -r mcp_server/requirements.txt
pip install -r agent/requirements.txt
```

**Step 3: Configure**

```bash
# Set up environment
cp .env.example .env

# Edit with production values
nano .env
```

**Step 4: Create Service**

Create `/etc/systemd/system/accessibility-mcp.service`:

```ini
[Unit]
Description=Accessibility MCP Server
After=network.target

[Service]
Type=simple
User=www-data
WorkingDirectory=/opt/accessibility-mcp
Environment="PATH=/opt/accessibility-mcp/venv/bin"
ExecStart=/opt/accessibility-mcp/venv/bin/python mcp_server/server.py
Restart=always
RestartSec=10

[Install]
WantedBy=multi-user.target
```

**Step 5: Start Service**

```bash
sudo systemctl daemon-reload
sudo systemctl enable accessibility-mcp
sudo systemctl start accessibility-mcp
sudo systemctl status accessibility-mcp
```

---

### Option 2: Docker Deployment

**Create Dockerfile**

```dockerfile
# Dockerfile
FROM python:3.10-slim

# Install system dependencies
RUN apt-get update && apt-get install -y \
    wget \
    gnupg \
    unzip \
    && wget -q -O - https://dl-ssl.google.com/linux/linux_signing_key.pub | apt-key add - \
    && echo "deb [arch=amd64] http://dl.google.com/linux/chrome/deb/ stable main" >> /etc/apt/sources.list.d/google-chrome.list \
    && apt-get update \
    && apt-get install -y google-chrome-stable \
    && rm -rf /var/lib/apt/lists/*

# Install ChromeDriver
RUN CHROMEDRIVER_VERSION=`curl -sS chromedriver.storage.googleapis.com/LATEST_RELEASE` && \
    wget -O /tmp/chromedriver.zip https://chromedriver.storage.googleapis.com/$CHROMEDRIVER_VERSION/chromedriver_linux64.zip && \
    unzip /tmp/chromedriver.zip -d /usr/local/bin/ && \
    rm /tmp/chromedriver.zip && \
    chmod +x /usr/local/bin/chromedriver

# Set working directory
WORKDIR /app

# Copy application files
COPY mcp_server/ ./mcp_server/
COPY agent/ ./agent/
COPY tests/ ./tests/
COPY examples/ ./examples/
COPY .env.example .env

# Install Python dependencies
RUN pip install --no-cache-dir -r mcp_server/requirements.txt
RUN pip install --no-cache-dir -r agent/requirements.txt

# Expose port (if needed)
# EXPOSE 8000

# Run application
CMD ["python", "run_agent.py"]
```

**Create docker-compose.yml**

```yaml
version: '3.8'

services:
  accessibility-mcp:
    build: .
    container_name: accessibility-mcp
    environment:
      - ANTHROPIC_API_KEY=${ANTHROPIC_API_KEY}
      - HEADLESS_BROWSER=true
      - BROWSER_TIMEOUT=30000
    volumes:
      - ./reports:/app/reports
    restart: unless-stopped
```

**Deploy with Docker**

```bash
# Build image
docker-compose build

# Run container
docker-compose up -d

# View logs
docker-compose logs -f

# Stop container
docker-compose down
```

---

## CI/CD Integration

### GitHub Actions

Create `.github/workflows/accessibility-check.yml`:

```yaml
name: Accessibility Check

on:
  push:
    branches: [ main, develop ]
  pull_request:
    branches: [ main ]
  schedule:
    - cron: '0 2 * * *'  # Daily at 2 AM

jobs:
  accessibility-test:
    runs-on: ubuntu-latest

    steps:
    - uses: actions/checkout@v3

    - name: Set up Python
      uses: actions/setup-python@v4
      with:
        python-version: '3.10'

    - name: Install Chrome
      run: |
        wget -q -O - https://dl-ssl.google.com/linux/linux_signing_key.pub | sudo apt-key add -
        sudo sh -c 'echo "deb [arch=amd64] http://dl.google.com/linux/chrome/deb/ stable main" >> /etc/apt/sources.list.d/google.list'
        sudo apt-get update
        sudo apt-get install -y google-chrome-stable

    - name: Install dependencies
      run: |
        pip install -r mcp_server/requirements.txt
        pip install -r agent/requirements.txt

    - name: Run tests
      run: |
        python tests/test_tools.py
        python tests/test_error_handling.py

    - name: Scan production site
      env:
        ANTHROPIC_API_KEY: ${{ secrets.ANTHROPIC_API_KEY }}
      run: |
        python -c "
        import asyncio
        from agent.cli_agent import AccessibilityAgent

        async def scan():
            agent = AccessibilityAgent()
            await agent.initialize()
            result = await agent.process_prompt('Check accessibility for https://yoursite.com')
            print(result)
            await agent.shutdown()

        asyncio.run(scan())
        "

    - name: Upload report
      uses: actions/upload-artifact@v3
      with:
        name: accessibility-report
        path: reports/
```

### GitLab CI

Create `.gitlab-ci.yml`:

```yaml
stages:
  - test
  - scan

test:
  stage: test
  image: python:3.10
  before_script:
    - apt-get update
    - apt-get install -y wget gnupg
    - wget -q -O - https://dl-ssl.google.com/linux/linux_signing_key.pub | apt-key add -
    - echo "deb [arch=amd64] http://dl.google.com/linux/chrome/deb/ stable main" >> /etc/apt/sources.list.d/google-chrome.list
    - apt-get update
    - apt-get install -y google-chrome-stable
    - pip install -r mcp_server/requirements.txt
    - pip install -r agent/requirements.txt
  script:
    - python tests/test_tools.py
    - python tests/test_error_handling.py

accessibility-scan:
  stage: scan
  image: python:3.10
  before_script:
    - apt-get update && apt-get install -y google-chrome-stable
    - pip install -r mcp_server/requirements.txt
    - pip install -r agent/requirements.txt
  script:
    - python scripts/scan_production.py
  artifacts:
    paths:
      - reports/
    expire_in: 1 week
```

---

## Performance Tuning

### Browser Optimization

```python
# In .env
HEADLESS_BROWSER=true
BROWSER_TIMEOUT=30000

# Disable unnecessary features
chrome_options.add_argument('--disable-extensions')
chrome_options.add_argument('--disable-gpu')
chrome_options.add_argument('--no-sandbox')
chrome_options.add_argument('--disable-dev-shm-usage')
```

### Concurrent Scanning

```python
# Scan multiple URLs in parallel
import asyncio

urls = [
    'https://example1.com',
    'https://example2.com',
    'https://example3.com',
]

tasks = [scan_url(url) for url in urls]
results = await asyncio.gather(*tasks)
```

### Caching

```python
# Cache results for repeat scans
import hashlib
from functools import lru_cache

@lru_cache(maxsize=100)
def get_cached_scan(url: str, level: str):
    # Implementation
    pass
```

---

## Monitoring & Logging

### Application Logging

```python
# Configure structured logging
import logging
import json

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('accessibility_mcp.log'),
        logging.StreamHandler()
    ]
)

# Log to JSON for analysis
logger = logging.getLogger(__name__)
logger.info(json.dumps({
    'event': 'scan_completed',
    'url': url,
    'violations': count,
    'duration_ms': duration
}))
```

### Metrics Collection

```python
# Track key metrics
metrics = {
    'scans_total': 0,
    'scans_failed': 0,
    'avg_scan_time_ms': 0,
    'violations_found': 0
}
```

### Health Check Endpoint

```python
# Add health check
async def health_check():
    return {
        'status': 'healthy',
        'version': '1.0.0',
        'uptime': get_uptime(),
        'last_scan': last_scan_time
    }
```

---

## Security Considerations

### API Key Management

```bash
# Use environment variables
export ANTHROPIC_API_KEY="sk-ant-xxxxx"

# Or use secret management
aws secretsmanager get-secret-value --secret-id anthropic-api-key
```

### Input Validation

```python
# Validate URLs
from urllib.parse import urlparse

def is_valid_url(url: str) -> bool:
    try:
        result = urlparse(url)
        return all([result.scheme, result.netloc])
    except:
        return False
```

### Rate Limiting

```python
# Implement rate limiting
from time import time

class RateLimiter:
    def __init__(self, max_requests: int, window_seconds: int):
        self.max_requests = max_requests
        self.window_seconds = window_seconds
        self.requests = []

    def allow_request(self) -> bool:
        now = time()
        self.requests = [r for r in self.requests if r > now - self.window_seconds]
        if len(self.requests) < self.max_requests:
            self.requests.append(now)
            return True
        return False
```

---

## Troubleshooting

### Common Issues

**Issue: ChromeDriver version mismatch**
```bash
# Check Chrome version
google-chrome --version

# Install matching ChromeDriver
# Download from: https://chromedriver.chromium.org/downloads
```

**Issue: Permission denied**
```bash
# Fix permissions
chmod +x /usr/local/bin/chromedriver
```

**Issue: API key not found**
```bash
# Check .env file
cat .env | grep ANTHROPIC_API_KEY

# Verify environment variable
echo $ANTHROPIC_API_KEY
```

**Issue: Timeout errors**
```bash
# Increase timeout in .env
BROWSER_TIMEOUT=60000
```

**Issue: Memory issues**
```bash
# Monitor memory
top -p $(pgrep python)

# Increase available memory or reduce concurrent scans
```

---

## Production Checklist

- [ ] All tests passing
- [ ] Environment variables configured
- [ ] API keys securely stored
- [ ] ChromeDriver installed and working
- [ ] Logging configured
- [ ] Monitoring set up
- [ ] Error handling tested
- [ ] Performance benchmarked
- [ ] Security review completed
- [ ] Documentation updated
- [ ] Backup strategy in place
- [ ] Rollback plan ready

---

## Support

For deployment issues:
1. Check logs: `tail -f accessibility_mcp.log`
2. Review [Troubleshooting](#troubleshooting)
3. Check [GitHub Issues](https://github.com/your-org/accessibility-mcp-poc/issues)

---

**Deployment Guide Version:** 1.0
**Last Updated:** October 1, 2025
