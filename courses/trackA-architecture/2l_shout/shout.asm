; 2l: reference solution
        .ORIG x3000
LOOP    GETC
        LD R1, NEG_NL
        ADD R1, R0, R1
        BRz FINISH
        LD R1, NEG_A
        ADD R1, R0, R1      ; R0 - 'a'
        BRn PRINT           ; below 'a': unchanged
        LD R1, NEG_Z
        ADD R1, R0, R1      ; R0 - 'z'
        BRp PRINT           ; above 'z': unchanged
        LD R1, NEG_CASE
        ADD R0, R0, R1      ; lowercase -> uppercase
PRINT   OUT
        BR LOOP
FINISH  OUT                 ; R0 still holds the newline
        HALT
NEG_NL  .FILL #-10
NEG_A   .FILL #-97
NEG_Z   .FILL #-122
NEG_CASE .FILL #-32
        .END
