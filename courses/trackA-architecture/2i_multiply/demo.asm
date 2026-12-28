; Demo for A2i: start with 1, and double it R2 times.
        .ORIG x3000
        AND R0, R0, #0      ; R0 = 0
        ADD R0, R0, #1      ; R0 = 1
LOOP    ADD R0, R0, R0      ; double it
        ADD R2, R2, #-1     ; one round less to do
        BRp LOOP            ; still more than 0? Then once more
        HALT
        .END
