; Demo for A2g: R3 = (R4 + 5) * 2
        .ORIG x3000
        ADD R3, R4, #5      ; R3 = R4 + 5
        ADD R3, R3, R3      ; R3 = R3 + R3, so twice as much
        HALT
        .END
