; Demo for A2j: print ONE letter.
        .ORIG x3000
        LD R0, LETTER       ; the VALUE that is stored at LETTER: 77
        OUT                 ; print the character with this number
        HALT
LETTER  .FILL #77           ; 77 is M
        .END
