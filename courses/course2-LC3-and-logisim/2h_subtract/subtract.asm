; 2h: reference solution. R0 = R1 + (NOT R2 + 1)
        .ORIG x3000
        NOT R3, R2
        ADD R3, R3, #1      ; R3 = -R2
        ADD R0, R1, R3
        HALT
        .END
