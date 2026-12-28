; Demo for A2k: compare two numbers. R0 = 1 when R1 is bigger than R2, else 0.
        .ORIG x3000
        AND R0, R0, #0      ; the answer is 0, unless ...
        NOT R3, R2
        ADD R3, R3, #1      ; R3 = -R2 (from A2h)
        ADD R3, R1, R3      ; R3 = R1 - R2
        BRnz DONE           ; negative or zero: R1 isn't bigger
        ADD R0, R0, #1      ; ... we get here
DONE    HALT
        .END
