; scheme uses recursion mostly
(define (sum-range range)
    (if (zero? (length range)) 0
        ; car is head of list, cdr is tail of the list
        (+ (sum-range (cdr range)) (car range))
    )
)

(define (sum-even-range range)
    (cond ((zero? (length range)) 0)
        ((zero? (modulo (car range) 2)) (+ (sum-even-range (cdr range)) (car range)))
        (else (+ (sum-even-range (cdr range)) 0))
    )   
)

(define (sum-odd-range range)
    (cond ((zero? (length range)) 0)
        ((zero? (modulo (car range) 2)) (+ (sum-odd-range (cdr range)) 0))
        (else (+ (sum-odd-range (cdr range)) (car range)))
    )   
)

(define (print data)
    (display data)
    (display "\n")
)

(define (input prompt)
    (display prompt)
    (read)
)

(define num (input "Provide a Number: "))
(define range (iota num 1))
(print (sum-range range))
(print (sum-even-range range))
(print (sum-odd-range range))