(load "library.scm")

(define (print data)
    (display "From import.scm:")
    (newline)
    (display data)
    (newline)
)

; loading library.scm after import print overwrites the "from import" version of print

(print test)