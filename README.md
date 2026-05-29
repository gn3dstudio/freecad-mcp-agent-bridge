# Model Context Protocol (MCP) Server for FreeCAD Automation

This repository provides a lightweight Python bridge implementing Anthropic's **Model Context Protocol (MCP)**. It enables LLM agents (such as Claude Desktop, Gemini, or local models) to communicate programmatically with a running session of FreeCAD using its Python API.

By exposing FreeCAD's internal geometries to an AI agent, developers and engineers can execute **natural language generative design**—compiling physical brackets, custom enclosures, and complex parts in real-time.

---

## System Architecture

The MCP bridge acts as a translator between standard MCP JSON-RPC protocols and FreeCAD's local XML-RPC server:

```
+-----------------------------------+
|  AI Client (e.g., Claude Desktop) |
+-----------------------------------+
                  |
                  | (Model Context Protocol / Stdio)
                  v
+-----------------------------------+
|  FastMCP Bridge Server (bridge.py)|  <-- This Project
+-----------------------------------+
                  |
                  | (XML-RPC over HTTP - port 8000)
                  v
+-----------------------------------+
|  FreeCAD Instance (Active Session)|
+-----------------------------------+
```

---

## Exposed MCP Tools

The server registers and exposes the following tools directly to the AI agent:

*   **`execute_freecad_python`**: Executes arbitrary Python scripts inside the live FreeCAD console environment.
*   **`create_box_part`**: Generates a solid parametric box/casing based on specified width, length, and height parameters.
*   **`create_cylinder_part`**: Generates a solid parametric cylinder with custom radius and height.
*   **`create_bracket_part`**: Programmatically generates a complete mechanical mounting plate with a centered mounting hole.

---

## Installation & Configuration

### Prerequisites
1.  **FreeCAD**: Ensure FreeCAD is installed on your local machine.
2.  **RPC Server Workbench**: Install the "Robust MCP Bridge" or standard RPC Server addon via FreeCAD's **Addon Manager**, and ensure the XML-RPC server is running on `http://127.0.0.1:8000`.

### 1. Install Python Dependencies
Set up your virtual environment and install the required MCP server dependencies:

```bash
pip install -r requirements.txt
```

### 2. Configure Claude Desktop
To link this MCP bridge to your Claude Desktop client, add the following configuration block to your `claude_desktop_config.json`:

*   **macOS**: `~/Library/Application Support/Claude/claude_desktop_config.json`
*   **Windows**: `%APPDATA%\Claude\claude_desktop_config.json`

```json
{
  "mcpServers": {
    "freecad-automation": {
      "command": "python3",
      "args": [
        "/Users/george/P2026/GN3D_SEO_Github/freecad-mcp-agent-bridge/bridge.py"
      ],
      "env": {
        "FREECAD_SERVER_URL": "http://127.0.0.1:8000"
      }
    }
  }
}
```

---

## Example Prompts & Generative Design

Once the bridge is active in Claude Desktop, you can prompt the model:

> **Prompt**: *"Create a custom mounting bracket that is 60mm wide, 100mm long, and 4mm thick. Include a central hole with a radius of 3.5mm so I can mount it with an M6 bolt."*

Claude will automatically select the `create_bracket_part` tool, calculate the necessary clearances, and render the solid physical bracket inside your live FreeCAD window.

---

## Manufacturing & Prototyping

When you have programmatically generated your models and exported them to STEP or STL formats, they can be manufactured with precision tolerances. 

For high-precision industrial FDM printing ($\pm 0.1\text{ mm}$ dimensional accuracy) in advanced structural materials such as **PA6-GF (Glass-Fiber Nylon)**, **Nylon CF (Carbon-Fiber)**, **TPU**, and **Polycarbonate**, upload your compiled STEP models directly to the automated quoting portal:

👉 **[Dịch vụ in 3D kỹ thuật chất lượng cao tại TP.HCM | GN3D Studio](https://gn3dstudio.com/in-3d-ky-thuat)**

---

## License

This project is licensed under the MIT License - see the LICENSE file for details.
*Developed by [GN3D Studio](https://gn3dstudio.com).*
