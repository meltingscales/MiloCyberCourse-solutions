; Demo for A2l: read one character. Print an exclamation mark three times, and anything else once.
        .ORIG x3000
        GETC                ; the character is in R0 now
        LD R1, NEG_MARK     ; -33 is too far for #, so it comes from memory
        ADD R1, R0, R1      ; R0 - 33: zero when R0 is '!'
        BRnp ONCE           ; not zero: it's something else
        OUT
        OUT
ONCE    OUT
        HALT
NEG_MARK .FILL #-33         ; '!' is 33
        .END
