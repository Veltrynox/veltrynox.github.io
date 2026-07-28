#!/usr/bin/env python3
"""
Mur Programming Language 🐾
Inspired by cat sounds!
"""

import sys
import re

def transpile_mur(code: str) -> str:
    """Transpiles Mur code into valid Python code."""
    lines = code.splitlines()
    py_lines = []
    indent_level = 0
    
    for line in lines:
        stripped = line.strip()
        
        # Skip empty lines or comments
        if not stripped or stripped.startswith("#"):
            py_lines.append("    " * indent_level + stripped)
            continue
            
        # Handle lines starting with }
        if stripped.startswith("}"):
            indent_level = max(0, indent_level - 1)
            stripped = stripped[1:].strip()
            if not stripped:
                continue
            
        # 1. MurClass & MurFunction
        line_code = re.sub(r'\bMurClass\b', 'class', stripped)
        line_code = re.sub(r'\bMurFunction\b', 'def', line_code)
        
        # 2. Data Types & Variable Declarations
        line_code = re.sub(r'\bmew\b\s+', '', line_code)          # Integer type keyword
        line_code = re.sub(r'\bmeow\b\s+', '', line_code)         # Float type keyword
        line_code = re.sub(r'\bpurr_str\b\s+', '', line_code)     # String type keyword
        line_code = re.sub(r'\bmiau\b\s+', '', line_code)         # Boolean type keyword
        line_code = re.sub(r'\byarn_ball\b\s+', '', line_code)    # List/Array type keyword
        line_code = re.sub(r'\bcat_tree\b\s+', '', line_code)     # Dict/Object type keyword
        
        # Boolean Values & Null
        line_code = re.sub(r'\bpurr_true\b', 'True', line_code)
        line_code = re.sub(r'\bhiss_false\b', 'False', line_code)
        line_code = re.sub(r'\bempty_bowl\b', 'None', line_code)
        
        # 3. Built-in Actions
        line_code = re.sub(r'\bpurr\b', 'print', line_code)        # Output print
        line_code = re.sub(r'\bhisss\b', 'raise Exception', line_code) # Exception throw
        line_code = re.sub(r'\bnew\b\s+', '', line_code)
        
        # Handle block openings with `{`
        if line_code.endswith("{"):
            line_code = line_code[:-1].rstrip()
            if not line_code.endswith(":"):
                line_code += ":"
            py_lines.append("    " * indent_level + line_code)
            indent_level += 1
        else:
            py_lines.append("    " * indent_level + line_code)
            
    return "\n".join(py_lines)

def run_mur(code: str):
    """Executes Mur code string."""
    py_code = transpile_mur(code)
    env = {}
    exec(py_code, env)

if __name__ == "__main__":
    if len(sys.argv) > 1:
        filepath = sys.argv[1]
        with open(filepath, "r") as f:
            code = f.read()
        print("🐾 Executing Mur program...")
        print("----------------------------")
        run_mur(code)
    else:
        print("Usage: python3 mur.py <script.mur>")
