import string

def get_strings(filepath):
    with open(filepath, 'rb') as f:
        content = f.read()
    strings = []
    curr = []
    for b in content:
        if chr(b) in string.printable and b >= 32 and b < 127:
            curr.append(chr(b))
        else:
            if len(curr) >= 4:
                strings.append("".join(curr))
            curr = []
    if len(curr) >= 4:
        strings.append("".join(curr))
    return strings

print("=== _config.pyc strings ===")
for s in get_strings("d:/AI20K/Day 13/Day-13-Lab-Observathon.beta/observathon-sim.exe_extracted/PYZ.pyz_extracted/observathon_sim/_config.pyc"):
    print(s)

print("\n=== _faults.pyc strings ===")
for s in get_strings("d:/AI20K/Day 13/Day-13-Lab-Observathon.beta/observathon-sim.exe_extracted/PYZ.pyz_extracted/observathon_sim/_faults.pyc"):
    print(s)
