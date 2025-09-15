; Jomikael Ruiz
; lp2.scm
; 2/23/25

; sum range function
(define (sum-range range)
    (if (zero? (length range)) 0
        ; car is head of list, cdr is tail of the list
        (+ (sum-range (cdr range)) (car range))
    )
)

; modified fibonacci sequence function
(define (even-fibo prev curr l)
    ; reverses list if curr goes over limit
    (cond ((> curr 1000000000) (reverse l))
        ; adds to list if even term, then recursive call
        ((zero? (modulo curr 2)) (even-fibo curr (+ curr prev) (cons curr l)))
        (else (even-fibo curr (+ curr prev) l))
    )
)

; printing data function
(define (print data)
    (display "Sum of Even Fibonacci Numbers: ")
    (display data)
    (display "\n")
)

; defines even-terms as a variable that has a list of all even fibo terms
(define even-terms (even-fibo 1 2 (list)))
; prints the result of the sum-range function after even-terms is passed through
(print (sum-range even-terms))