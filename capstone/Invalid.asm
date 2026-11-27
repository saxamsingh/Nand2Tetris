// Invalid.asm - Sample file with deliberate syntax errors
// Used to test K mod 3 = 1 extra feature (clear line-numbered error messages)

@2
D=A
@3
INVALID_INSTR
@123bad
(UNCLOSED
D=D+A
@0
M=D
