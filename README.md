# Nand to Tetris – I (ETCCNT301) Capstone Project

**Make the Computer Draw a Box**  
School of Engineering & Technology, K.R. Mangalam University

| Field | Value |
| --- | --- |
| **Student Name** | Saksham Singh |
| **Roll Number** | `2501730270` |
| **Personal Number (`K`)** | `70` (last two digits of roll number) |
| **Box Start Row** | Row `70` (`SCREEN + 32 × 70 = 16384 + 2240 = 18624`) |
| **Box Dimensions** | `20` rows tall (rows `70..89`) × `48` pixels wide (`16 × ((70 mod 4) + 1) = 3` words from left edge) |
| **Assembler Extra Feature** | `K mod 3 = 70 mod 3 = 1` — prints a clear error message with source line number (e.g., `Line 7: invalid instruction`) instead of crashing |

---

## Repository Structure

```text
Nand2Tetris/
├── README.md
└── capstone/
    ├── CPU.hdl                                         # Part A: Hack CPU
    ├── Memory.hdl                                      # Part A: Hack Memory Map (RAM16K + Screen + Keyboard)
    ├── Computer.hdl                                    # Part A: Top-level Hack Computer
    ├── assembler.py                                    # Part B: Two-pass Python Hack Assembler (K mod 3 = 1)
    ├── Box.asm                                         # Part C: Interactive 48x20 box at Row 70
    ├── Box.hack                                        # Part C: Assembled using capstone/assembler.py
    ├── Add.asm / Add.hack                              # Part B verification (6 instructions)
    ├── Max.asm / Max.hack                              # Part B verification (16 instructions)
    ├── Rect.asm / Rect.hack                            # Part B verification (25 instructions)
    ├── Pong.asm / Pong.hack                            # Part B verification (27,483 instructions)
    ├── Invalid.asm                                     # Part B extra-feature test (invalid lines)
    ├── Capstone_Report_Saksham_Singh_2501730270.pdf    # 4-page Capstone Project Report
    └── screenshots/                                    # Official Hardware Simulator & CPU Emulator screenshots
```

---

## Verification Summary

### Part A — Hack Computer (`CPU.hdl`, `Memory.hdl`, `Computer.hdl`)
All five official Nand2Tetris Hardware Simulator tests pass (`End of script - Comparison ended successfully`):
- `CPU.tst` & `CPU-external.tst`
- `Memory.tst`
- `ComputerAdd.tst`
- `ComputerMax.tst`
- `ComputerRect.tst`

### Part B — Hack Assembler (`capstone/assembler.py`)
```bash
python capstone/assembler.py capstone/Add.asm
python capstone/assembler.py capstone/Max.asm
python capstone/assembler.py capstone/Rect.asm
python capstone/assembler.py capstone/Pong.asm
python capstone/assembler.py capstone/Invalid.asm
```
- `Add.hack`, `Max.hack`, `Rect.hack`, and `Pong.hack` match the official Nand2Tetris assembler output **100% line-for-line**.
- Running on `Invalid.asm` cleanly reports errors with source line numbers without crashing:
  ```text
  Line 7: invalid instruction 'INVALID_INSTR'
  Line 8: invalid instruction '@123bad'
  Line 9: invalid instruction '(UNCLOSED'
  ```

### Part C — Box Program (`capstone/Box.asm` & `capstone/Box.hack`)
```bash
python capstone/assembler.py capstone/Box.asm capstone/Box.hack
```
- Verified in the official Nand2Tetris **CPU Emulator**:
  - Holding any key sets `RAM[18624 + 32*r + w] = -1` for `r = 0..19` and `w = 0..2` (rows 70–89, 48 pixels wide from left edge).
  - Releasing the key resets all box words back to `0`.

![Box.hack running in official CPU Emulator](capstone/screenshots/06_Box_CPUEmulator.png)
