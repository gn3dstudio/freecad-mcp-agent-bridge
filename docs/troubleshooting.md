# Troubleshooting Guide - FreeCAD MCP Agent Bridge

This guide helps resolve common technical issues encountered while setting up and running the Model Context Protocol (MCP) server bridge for FreeCAD.

## 1. Connection Refused (XML-RPC Port 8000)

### Symptoms:
- Agent returns: `Failed to connect to FreeCAD RPC server at http://127.0.0.1:8000`
- Python console logs: `ConnectionRefusedError: [Errno 61] Connection refused`

### Causes:
- FreeCAD is not running.
- The RPC server workbench/addon inside FreeCAD has not been started.

### Solutions:
1. Ensure FreeCAD is open and running.
2. Verify you have installed the **Robust MCP Bridge** or standard RPC Workbench.
3. Open the FreeCAD macro console or addon toolbar and ensure the XML-RPC server is running and listening on port `8000`. You can test connection via your terminal:
   ```bash
   curl http://127.0.0.1:8000
   ```
   If it returns an XML payload (or a response indicating an XML-RPC endpoint), the server is healthy.

---

## 2. Model Execution Timeout or UI Freeze

### Symptoms:
- Claude Desktop or Gemini agent times out waiting for `create_bracket_part` or `execute_freecad_python`.
- FreeCAD UI temporarily freezes or becomes unresponsive.

### Causes:
- FreeCAD performs all operations on a single main thread. Complex geometry updates or continuous `recompute()` loops can block UI events.
- An infinite loop is executed in the raw python script.

### Solutions:
- Keep geometric scripts optimized. Avoid calling `doc.recompute()` multiple times inside loops.
- If a script is frozen, force-quit FreeCAD and restart the session.

---

## 3. FastMCP Library Import Failures

### Symptoms:
- Command `python3 bridge.py` fails with `ModuleNotFoundError: No module named 'mcp'`.

### Causes:
- The package was installed outside the active virtual environment.

### Solutions:
1. Make sure you activate your environment before running the server:
   ```bash
   source venv/bin/activate
   ```
2. Re-install the packages from the requirements manifest:
   ```bash
   pip install --force-reinstall -r requirements.txt
   ```
