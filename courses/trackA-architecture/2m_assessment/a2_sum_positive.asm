; A2m, version A: add up only the positive numbers.
;
; The grader puts:
;     R1 = address of the first number (e.g. x4000)
;     R2 = how many numbers there are (at least 1)
; When you HALT:  R0 = all the numbers that are bigger than 0, added up. The others are left out.
;
; Try it from the main course folder:
;     py grader/lc3.py run courses/trackA-architecture/2m_assessment/a2_sum_positive.asm --set R1=x4000 --set R2=3 --mem x4000=5 --mem x4001=#-2 --mem x4002=9
; (With these three numbers, R0 is 14.)

        .ORIG x3000
        AND R0, R0, #0      ; the sum
NEXT    LDR R3, R1, #0      ; this number (also sets the condition codes)
        BRnz SKIP           ; not positive: leave it out
        ADD R0, R0, R3
SKIP    ADD R1, R1, #1
        ADD R2, R2, #-1
        BRp NEXT
        HALT
        .END
