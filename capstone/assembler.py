#!/usr/bin/env python3
"""
Hack Assembler - Part B (Nand to Tetris - I, ETCCNT301)
Student: Saksham Singh | Roll No: 2501730270 | Personal Number K = 70
Extra Feature (K mod 3 = 70 mod 3 = 1):
    For a wrong line, print a clear message with the line number
    (e.g. Line 7: invalid instruction) instead of crashing.
"""

import os
import re
import sys

SYMBOLS = {
    "SP": 0, "LCL": 1, "ARG": 2, "THIS": 3, "THAT": 4,
    "SCREEN": 16384, "KBD": 24576,
}
for _i in range(16):
    SYMBOLS[f"R{_i}"] = _i

COMP_TABLE = {
    "0":   "0101010", "1":   "0111111", "-1":  "0111010",
    "D":   "0001100", "A":   "0110000", "M":   "1110000",
    "!D":  "0001101", "!A":  "0110001", "!M":  "1110001",
    "-D":  "0001111", "-A":  "0110011", "-M":  "1110011",
    "D+1": "0011111", "A+1": "0110111", "M+1": "1110111",
    "D-1": "0001110", "A-1": "0110010", "M-1": "1110010",
    "D+A": "0000010", "D+M": "1000010",
    "D-A": "0010011", "D-M": "1010011",
    "A-D": "0000111", "M-D": "1000111",
    "D&A": "0000000", "D&M": "1000000",
    "D|A": "0010101", "D|M": "1010101",
}

DEST_TABLE = {
    "":    "000", "M":   "001", "D":   "010", "MD":  "011",
    "A":   "100", "AM":  "101", "AD":  "110", "AMD": "111",
}

JUMP_TABLE = {
    "":    "000", "JGT": "001", "JEQ": "010", "JGE": "011",
    "JLT": "100", "JNE": "101", "JLE": "110", "JMP": "111",
}

SYMBOL_RE = re.compile(r"^[A-Za-z_.$:][A-Za-z0-9_.$:]*$")


def clean_line(raw):
    """Remove inline comments and whitespace."""
    return raw.split("//", 1)[0].strip().replace(" ", "").replace("\t", "")


def parse_instruction(inst, line_no):
    """Parse a C-instruction (dest=comp;jump) or raise ValueError with line number."""
    dest, comp, jump = "", inst, ""

    if "=" in comp:
        parts = comp.split("=")
        if len(parts) != 2 or not parts[0]:
            raise ValueError(f"Line {line_no}: invalid instruction '{inst}'")
        dest, comp = parts[0], parts[1]

    if ";" in comp:
        parts = comp.split(";")
        if len(parts) != 2 or not parts[1]:
            raise ValueError(f"Line {line_no}: invalid instruction '{inst}'")
        comp, jump = parts[0], parts[1]

    if dest not in DEST_TABLE or comp not in COMP_TABLE or jump not in JUMP_TABLE:
        raise ValueError(f"Line {line_no}: invalid instruction '{inst}'")

    return dest, comp, jump


def assemble(filename):
    """Two-pass Hack assembler with line-numbered error reporting (K mod 3 = 1)."""
    with open(filename, "r", encoding="utf-8") as f:
        raw_lines = f.readlines()

    symbol_table = dict(SYMBOLS)
    clean_lines = []
    errors = []
    rom_addr = 0

    # First reading: remove comments/blank lines and record (LABEL) ROM addresses
    for line_no, raw in enumerate(raw_lines, start=1):
        line = clean_line(raw)
        if not line:
            continue
        if line.startswith("(") or line.endswith(")"):
            if line.startswith("(") and line.endswith(")") and SYMBOL_RE.match(line[1:-1]):
                symbol_table[line[1:-1]] = rom_addr
            else:
                errors.append((line_no, f"Line {line_no}: invalid instruction '{line}'"))
        else:
            clean_lines.append((line_no, line))
            rom_addr += 1

    # Second reading: translate A-instructions and C-instructions into 16-bit binary
    next_ram = 16
    output_lines = []
    for line_no, inst in clean_lines:
        if inst.startswith("@"):
            val = inst[1:]
            if not val:
                errors.append((line_no, f"Line {line_no}: invalid instruction '{inst}'"))
                continue
            if val.isdigit():
                addr = int(val)
                if addr < 0 or addr > 32767:
                    errors.append((line_no, f"Line {line_no}: invalid instruction '{inst}' (address out of range)"))
                    continue
            elif SYMBOL_RE.match(val):
                if val not in symbol_table:
                    symbol_table[val] = next_ram
                    next_ram += 1
                addr = symbol_table[val]
            else:
                errors.append((line_no, f"Line {line_no}: invalid instruction '{inst}'"))
                continue
            output_lines.append(format(addr, "016b"))
        else:
            try:
                dest, comp, jump = parse_instruction(inst, line_no)
                binary = "111" + COMP_TABLE[comp] + DEST_TABLE[dest] + JUMP_TABLE[jump]
                output_lines.append(binary)
            except ValueError as e:
                errors.append((line_no, str(e)))

    if errors:
        for _, msg in sorted(errors, key=lambda x: x[0]):
            print(msg)
        return None
    return output_lines


def main():
    if len(sys.argv) < 2:
        print("Usage: python assembler.py <input.asm> [output.hack]")
        sys.exit(1)

    asm_path = sys.argv[1]
    if not os.path.isfile(asm_path):
        print(f"Error: file '{asm_path}' not found.")
        sys.exit(1)

    hack_path = sys.argv[2] if len(sys.argv) > 2 else os.path.splitext(asm_path)[0] + ".hack"
    result = assemble(asm_path)
    if result is None:
        sys.exit(1)

    with open(hack_path, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(result) + "\n")

    print(f"Assembled {asm_path} -> {hack_path} ({len(result)} instructions)")


if __name__ == "__main__":
    main()
