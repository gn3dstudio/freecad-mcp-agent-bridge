#!/usr/bin/env python3
import sys
import os
import json
import xmlrpc.client
from mcp.server.fastmcp import FastMCP

# Initialize FastMCP Server
mcp = FastMCP("FreeCAD Automation Server")

# Initialize connection to FreeCAD XML-RPC server
# The FreeCAD XML-RPC server typically runs on port 8000 when started by the RPC workbench
FREECAD_URL = os.environ.get("FREECAD_SERVER_URL", "http://127.0.0.1:8000")

def get_rpc_server():
    """Initializes the XML-RPC client to connect to FreeCAD's local server."""
    return xmlrpc.client.ServerProxy(FREECAD_URL)

@mcp.tool()
def execute_freecad_python(script: str) -> str:
    """
    Executes raw Python commands inside the active FreeCAD session environment and returns the result.
    Use this to run complex geometric manipulations, document creations, or coordinate evaluations.
    """
    try:
        server = get_rpc_server()
        # Execute the python script via FreeCAD RPC
        result = server.run_code(script)
        return json.dumps({"status": "success", "result": str(result)})
    except Exception as e:
        return json.dumps({
            "status": "error", 
            "message": f"Failed to connect to FreeCAD RPC server at {FREECAD_URL}. Ensure FreeCAD is running and the RPC Server workbench is active.", 
            "details": str(e)
        })

@mcp.tool()
def create_box_part(width: float, length: float, height: float, label: str = "Parametric_Box") -> str:
    """
    Generates a solid box (casing) in the active FreeCAD document with the specified dimensions.
    """
    script = f"""
import FreeCAD as App
import Part
doc = App.ActiveDocument or App.newDocument("Generated_CAD")
obj = doc.addObject("Part::Box", "{label}")
obj.Width = {width}
obj.Length = {length}
obj.Height = {height}
doc.recompute()
"""
    return execute_freecad_python(script)

@mcp.tool()
def create_cylinder_part(radius: float, height: float, label: str = "Parametric_Cylinder") -> str:
    """
    Generates a solid parametric cylinder in the active FreeCAD document.
    Useful for holes, screw shafts, or circular mounting pins.
    """
    script = f"""
import FreeCAD as App
import Part
doc = App.ActiveDocument or App.newDocument("Generated_CAD")
obj = doc.addObject("Part::Cylinder", "{label}")
obj.Radius = {radius}
obj.Height = {height}
doc.recompute()
"""
    return execute_freecad_python(script)

@mcp.tool()
def create_bracket_part(width: float, length: float, thickness: float, hole_radius: float = 2.0, label: str = "Mounting_Bracket") -> str:
    """
    Generates a complete solid structural mounting bracket (flat plate with a central hole) 
    in FreeCAD. Factor in thickness for FDM stress-tolerances.
    """
    script = f"""
import FreeCAD as App
import Part
doc = App.ActiveDocument or App.newDocument("Generated_CAD")

# Create main base plate box
plate = doc.addObject("Part::Box", "{label}_Plate")
plate.Width = {width}
plate.Length = {length}
plate.Height = {thickness}

# Create center hole cylinder
hole = doc.addObject("Part::Cylinder", "{label}_Hole")
hole.Radius = {hole_radius}
hole.Height = {thickness} + 2.0
# Center the cylinder relative to the plate
hole.Placement.Base = App.Vector({width / 2.0}, {length / 2.0}, -1.0)

doc.recompute()

# Perform Boolean Cut operation
cut = doc.addObject("Part::Cut", "{label}")
cut.Base = plate
cut.Tool = hole

doc.recompute()
"""
    return execute_freecad_python(script)

if __name__ == "__main__":
    # Start the FastMCP server
    mcp.run()
