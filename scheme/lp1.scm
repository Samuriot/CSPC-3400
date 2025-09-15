; Jomikael Ruiz
; lp1.scm
; 2/16/25

; sum range function
(define (sum-3-5-range range)
    ; equivalence to switch case statement
    (cond ((zero? (length range)) 0)
        ; if modulo 3 == 0, add to the total sum & recursive call
        ((zero? (modulo (car range) 3)) (+ (sum-3-5-range (cdr range)) (car range)))
        ; if modulo 5 == 0, add to the total sum & recursive call
        ((zero? (modulo (car range) 5)) (+ (sum-3-5-range (cdr range)) (car range)))
        ; if not any of these statements, skip this number & recursive call
        (else (+ (sum-3-5-range (cdr range)) 0))
    )   
)

; printing data function for the multiples of 3 or 5
(define (print data)
    (display "Sum of multiples of 3 or 5: ")
    (display data)
    (display "\n")
)

; defines range as a variable
(define range (iota 29999 1))
; prints the result of the sum-3-5-range function after range is passed through
(print (sum-3-5-range range))