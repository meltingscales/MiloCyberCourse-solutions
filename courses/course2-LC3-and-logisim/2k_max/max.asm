; 2k: reference solution. R0 = max(mem[R1 .. R1+R2-1])
        .ORIG x3000
        LDR R0, R1, #0      ; best = first element
NEXT    ADD R1, R1, #1
        ADD R2, R2, #-1
        BRz DONE
        LDR R3, R1, #0      ; candidate
        NOT R4, R0
        ADD R4, R4, #1      ; R4 = -best
        ADD R4, R3, R4      ; candidate - best
        BRnz NEXT
        ADD R0, R3, #0      ; new best
        BR NEXT
DONE    HALT
        .END
