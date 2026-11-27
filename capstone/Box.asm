// Box.asm - Nand to Tetris - I (ETCCNT301) Capstone Project
// Student: Saksham Singh | Roll No: 2501730270 | K = 70
// Start Row: 70 (SCREEN + 32 * 70 = 16384 + 2240 = 18624)
// Height: 20 rows (rows 70 to 89)
// Width: 16 * ((70 mod 4) + 1) = 48 pixels (3 words from left edge)

(LOOP)
    @KBD
    D=M
    @KEY_PRESSED
    D;JNE

(KEY_RELEASED)
    @color
    M=0
    @INIT_BOX
    0;JMP

(KEY_PRESSED)
    @color
    M=-1

(INIT_BOX)
    @SCREEN
    D=A
    @2240
    D=D+A
    @row_addr
    M=D
    @20
    D=A
    @rows
    M=D

(ROW_LOOP)
    @rows
    D=M
    @LOOP
    D;JEQ

    @row_addr
    D=M
    @addr
    M=D

    @color
    D=M

    // Word 0 (pixels 0..15)
    @addr
    A=M
    M=D

    // Word 1 (pixels 16..31)
    @addr
    M=M+1
    A=M
    M=D

    // Word 2 (pixels 32..47)
    @addr
    M=M+1
    A=M
    M=D

    // Advance row_addr by 32 words (next screen row)
    @32
    D=A
    @row_addr
    M=D+M

    // Decrement remaining row count
    @rows
    M=M-1

    @ROW_LOOP
    0;JMP
