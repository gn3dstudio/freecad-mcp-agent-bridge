#!/usr/bin/env python3
"""
GN3D FreeCAD MCP Bridge Integration Test Client
This script demonstrates how to make programmatic calls to the XML-RPC endpoint
running inside FreeCAD directly, simulating the actions the MCP bridge takes.
"""

import sys
import xmlrpc.client

def main():
    server_url = "http://127.0.0.1:8000"
    print(f"Connecting to FreeCAD XML-RPC server at {server_url}...")
    
    try:
        # Establish link with local FreeCAD XML-RPC interface
        server = xmlrpc.client.ServerProxy(server_url)
        
        # Test 1: Ping the server by executing a simple code chunk
        print("\n[Test 1] Pinging session environment...")
        ping_code = "print('Hello from GN3D MCP Bridge Integration Client')"
        result = server.run_code(ping_code)
        print(f"Response: {result}")
        
        # Test 2: Create a simple parametric plate box
        print("\n[Test 2] Compiling parametric box part...")
        box_code = """
import FreeCAD as App
import Part
doc = App.ActiveDocument or App.newDocument("Integration_Test")
box = doc.addObject("Part::Box", "IntegrationBox")
box.Width = 50.0
box.Length = 80.0
box.Height = 10.0
doc.recompute()
"""
        result = server.run_code(box_code)
        print(f"Response: {result}")
        print("Parametric Box successfully built inside FreeCAD UI.")
        
    except ConnectionRefusedError:
        print("\n[ERROR] Connection Refused.")
        print(f"Could not reach FreeCAD RPC on {server_url}.")
        print("Please ensure FreeCAD is open and the RPC Server is running.")
        sys.exit(1)
    except Exception as e:
        print(f"\n[ERROR] Test failed: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
