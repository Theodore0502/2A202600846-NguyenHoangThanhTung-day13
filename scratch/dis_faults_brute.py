import marshal
import dis

with open("d:/AI20K/Day 13/Day-13-Lab-Observathon.beta/observathon-sim.exe_extracted/PYZ.pyz_extracted/observathon_sim/_faults.pyc", "rb") as f:
    data = f.read()

# Try offsets from 0 to 32
for offset in range(32):
    try:
        code = marshal.loads(data[offset:])
        print(f"Success at offset {offset}!")
        dis.dis(code)
        break
    except Exception as e:
        pass
