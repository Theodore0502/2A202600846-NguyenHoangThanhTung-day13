import marshal
import dis
import io
import sys

def disassemble_recursive(code_obj, out):
    out.write(f"\n========================================\nDisassembling: {code_obj.co_name}\n========================================\n")
    dis.dis(code_obj, file=out)
    for const in code_obj.co_consts:
        if isinstance(const, type(code_obj)):
            disassemble_recursive(const, out)

with open("d:/AI20K/Day 13/Day-13-Lab-Observathon.beta/observathon-sim.exe_extracted/PYZ.pyz_extracted/observathon_sim/_faults.pyc", "rb") as f:
    data = f.read()

# Try offsets from 0 to 32
for offset in range(32):
    try:
        code = marshal.loads(data[offset:])
        out = io.StringIO()
        disassemble_recursive(code, out)
        with open("scratch/faults_disassembly.txt", "w", encoding="utf-8") as f_out:
            f_out.write(out.getvalue())
        print("Successfully wrote disassembly to scratch/faults_disassembly.txt")
        break
    except Exception as e:
        pass
