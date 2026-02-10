# Check-Me
Check-Me is a Python-based utility designed to launch a hardened, sandbox-like browser instance using undetected-chromedriver. It is specifically configured to route all network traffic through a local proxy for analysis and prevents common browser behaviors like automatic downloads.

# Features
- Automation Bypass: Utilizes undetected-chromedriver and specific Chrome arguments to minimize detection by anti-bot services.
- Proxy Integration: Automatically routes all browser traffic through a local proxy server (defaulting to 127.0.0.1:8080).
- Enhanced Privacy: Operates in Incognito mode with background networking, syncing, and reporting disabled.
- Security Sandboxing: Explicitly denies all browser download requests via Chrome DevTools Protocol (CDP).
- Custom Interface: Features a stylized ASCII terminal interface using pyfiglet and colorama.

# Prerequisites
Before running the script, ensure you have the following installed:
- Python 3.x
- Google Chrome: The script is currently configured for Chrome version 143. (Change this as needed)
- mitmproxy: This script expects a proxy server to be active at http://127.0.0.1:8080.

# Installation
Clone this repository or save the script to your local machine.

Install dependancies
```
pip install requirements.txt
```

# Usage
The script requires a URL as a mandatory argument.
```
python main.py --url https://example.com
```

# Notes
Proxy Dependency: You must have mitmproxy (or another proxy service) running on port 8080 before executing the script, or the browser will fail to load any pages.

Error Handling: Tracebacks are currently suppressed for a cleaner user interface. If you encounter issues, you may need to adjust the sys.tracebacklimit in the source code for debugging.

# Disclaimer
I have tested this script on multiple different website where I have manually attmepted to download a file and where the site automatically attempts a download and nothing was saved to disk. Now that doesnt mean this is a bulletproof piece of code, use at your own discretion.
