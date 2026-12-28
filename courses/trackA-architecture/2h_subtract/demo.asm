; Demo for A2h: what NOT does to a number. Is R6 really minus R5?
        .ORIG x3000
        NOT R6, R5          ; every bit of R5, turned around
        HALT
        .END
