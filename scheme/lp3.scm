; Jomikael Ruiz
; CPSC 3400
; Little Program 3
; 3/2/25

; use tail recursion to calculate the number of nim-wins possible
(define (nim-win h1 h2 h3 num-wins)
    ; uses bitwise xor to calculate the nim-sum of the game
    (define nim-sum-one (logxor h1 h2))    
    (define nim-sum (logxor nim-sum-one h3))
    (cond 
        ; case 1: heap 1 is empty, end recursive trail and return out
        ((<= h1 0) num-wins)
        ; case 2: game is impossible to win because nim-sum = 0
        ((zero? nim-sum) (nim-win (- h1 1) (* (- h1 1) 2) (* (- h1 1) 3) num-wins))
        ; case 3: game is possible to win, add to num-wins
        (else (nim-win (- h1 1) (* (- h1 1) 2) (* (- h1 1) 3) (+ num-wins 1)))
    )
)

; printing data function for the number of nim heap wins
(define (print data)
    (display "Number of Nim Heap Configurations Where Current Player Wins: ")
    (display data)
    (display "\n")
)

(define start-n (expt 2 30))

(print (nim-win start-n (* 2 start-n) (* 3 start-n) 0))

