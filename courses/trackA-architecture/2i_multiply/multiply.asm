; 2i: reference solution
        .ORIG x3000
        AND R0, R0, #0      ; R0 = 0
        ADD R3, R2, #0      ; R3 = counter = R2 (also sets condition codes)
        BRz DONE            ; anything * 0 = 0
LOOP    ADD R0, R0, R1
        ADD R3, R3, #-1
        BRp LOOP
DONE    HALT
        .END
