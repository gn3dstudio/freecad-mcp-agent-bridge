# Shareable Promotional Content - FreeCAD MCP Agent Bridge

This file contains pre-written drafts for community engagement, designed to focus on engineering problem-solving and CAD automation rather than direct marketing.

---

## 1. LinkedIn Post Draft

**Hook**: AI is writing code, but can it design physical, manufactured brackets? 🛠️🤖

I just open-sourced a Model Context Protocol (MCP) server bridge that links AI agents directly to a live session of FreeCAD. 

Rather than copy-pasting code or messing with UI buttons, this bridge exposes FreeCAD's local python console and custom parametric commands as tools directly into LLMs (like Claude Desktop or Gemini).

**Key Capabilities**:
1. `execute_freecad_python`: Direct script execution inside FreeCAD's Python environment.
2. Parametric creation tools (`create_box_part`, `create_bracket_part`) that compile coordinates and features in real-time based on natural language queries.

Check out the full repository and setup instructions here: https://github.com/gn3dstudio/freecad-mcp-agent-bridge

#AI #CAD #GenerativeDesign #ModelContextProtocol #MechanicalEngineering #HardwareEngineering #FreeCAD #GN3DStudio

---

## 2. Dev.to Article Draft

**Title**: Bridging LLM Agents to FreeCAD: Direct Generative CAD via Model Context Protocol (MCP)

**Body**:
Modern LLM code generation is excellent, but bridging that code to real-time physical assembly is often a highly manual task involving file exports, terminal running, and GUI setup.

To solve this, we designed a lightweight FastMCP Python bridge that maps Anthropic’s Model Context Protocol (MCP) into FreeCAD's internal XML-RPC server workbench. 

### Why MCP for CAD?
Traditional AI tools output standard scripts that require manual copy-pasting. By utilizing FastMCP, we register local Python routines as "Tools" that LLM agents can call directly. When a user asks: *"Create a 60x100x4mm bracket with an M6 mounting hole in the center"*, the agent:
1. Translates the dimensional request to parameters.
2. Selects the `create_bracket_part` tool.
3. Transmits JSON-RPC command payloads to the bridge.
4. The bridge forwards the request to FreeCAD's XML-RPC server, compiling the solid parts live.

Read the setup guide and deploy your own generative CAD workspace:
👉 https://github.com/gn3dstudio/freecad-mcp-agent-bridge

---

## 3. Reddit Post Draft

**Subreddit**: r/FreeCAD or r/LocalLLaMA

**Title**: Programmatic Generative CAD: Open-sourcing an MCP Bridge to control FreeCAD with AI agents

**Body**:
Hey everyone,

I wanted to share a project I've been working on to integrate LLM agents programmatically with FreeCAD sessions. 

The project uses Anthropic's **Model Context Protocol (MCP)** to expose FreeCAD's Python execution API directly to AI clients (like Claude Desktop). This means you can prompt the AI in natural language, and it compiles, centers, and renders the solid parametric geometry in real-time in your active FreeCAD window.

It runs locally via a FastMCP server bridge connecting to FreeCAD's standard XML-RPC server port. 

Setup is straightforward and only takes a few lines of configuration in your client configuration. Check it out:
https://github.com/gn3dstudio/freecad-mcp-agent-bridge

Feedback and contributions are welcome!

---

## 4. Hacker News Submission Draft

**Title**: Show HN: Control FreeCAD programmatically using LLM agents and MCP

**Link**: `https://github.com/gn3dstudio/freecad-mcp-agent-bridge`

**Text/Description**:
This is a lightweight bridge connecting Anthropic's Model Context Protocol (MCP) to a live session of FreeCAD. It works by routing JSON-RPC tool calls from the AI client to FreeCAD's local XML-RPC server. It allows agents to perform generative physical design (compiling boxes, brackets, and custom coordinates) programmatically via natural language.
