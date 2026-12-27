"""
UDL Unit 8 -- worked solutions for lab.py
=========================================

Running this file is the same as running

    python3 lab.py --solution

It simply switches the SOLUTION flag on and hands over to lab.py, so the
answers live in exactly one place and can never drift apart.

Try each part yourself in lab.py before you read the bodies here.
"""
import os
import runpy
import sys

if "--solution" not in sys.argv:
    sys.argv.append("--solution")

_here = os.path.dirname(os.path.abspath(__file__))
runpy.run_path(os.path.join(_here, "lab.py"), run_name="__main__")
