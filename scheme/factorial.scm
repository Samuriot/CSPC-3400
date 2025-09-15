(define (fac-bad n)
    (if (<= n 1) 1
        (* n (fac-bad (- n 1)))
    )
)

(define (fac-good n a)
    (if (<= n 1) a
        (fac-good (- n 1) (* n a))
    )
)

(define (fibo-bad n)
    (if (< n 2) n
        (+ (fibo-bad (- n 1)) (fibo-bad (- n 2)))
    )
)

(define (fibo-good n prev curr)
    (cond ((zero? n) prev)
        ((= n 1) curr)
        ((fibo-good (- n 1) curr (+ prev curr)))
    )
)

(define (sum-range-good range acc)
    (if (zero? (length range)) acc
        (sum-range-good (cdr range) (+ acc (car range)))
    )

)

(define (print data)
    (display data)
    (display "\n")
)

(print (fibo-good 40 0 1))