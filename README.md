# Security Audit Dashboard

A real-time security monitoring dashboard built with Python and Flask. Displays live system health, open ports, and running processes in a clean dark UI.

## Features
- Real-time CPU, memory, and disk usage monitoring
- Multithreaded port scanner (ports 1-1024)
- Live process monitor sorted by CPU usage
- One-click refresh
- Color-coded alerts (green/yellow/red) based on resource usage

## Tech Stack
- Python 3
- Flask
- psutil
- HTML/CSS/JavaScript

## Setup
```bash
git clone https://github.com/abiral18/security-dashboard
cd security-dashboard
pip install flask psutil
python app.py
```

Visit `http://127.0.0.1:5000`

## Security Note
Only run on systems you own or have permission to audit.

## What it detects
- Open ports (flags common risks like port 445/SMB)
- High CPU/memory processes
- System resource anomalies