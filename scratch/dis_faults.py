import dis
import marshal

with open("d:/AI20K/Day 13/Day-13-Lab-Observathon.beta/observathon-sim.exe_extracted/PYZ.pyz_extracted/observathon_sim/_faults.pyc", "rb") as f:
    f.read(16) # Skip header for Python 3.12 (often 16 bytes: magic number, flags, mtime, size)
    code = marshal.load(f)

print("=== Disassembling _faults.pyc ===")
dis.dis(code)
