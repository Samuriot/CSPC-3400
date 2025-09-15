; Jomikael Ruiz
; CPSC 3400
; lp4.scm
; March 16th, 2025

; loads the deck into the program
(load "deck.scm")

; printing functions for display to console
(define (print-player-score score)
    (display "Player's Hand: ")
    (display score)
    (display "\n")
)

(define (print-dealer-score score)
    (display "Dealer's Hand: ")
    (display score)
    (display "\n")
)

(define (print-final score)
    (display "Number of blackjack hands where current player wins: ")
    (display score)
    (display "/10!")
    (display "\n")
)

(define (print data)
    (display data)
    (display "\n")
)

; parses card string and returns the value of the card
(define (calc-card-val card1)
    (define first-char (substring card1 0 1))
    (cond
        ; helper functions to check first character and assign value
        ((string-ci=? first-char "A") 1)
        ((string-ci=? first-char "K") 10)
        ((string-ci=? first-char "Q") 10)
        ((string-ci=? first-char "J") 10)
        ((string-ci=? first-char "T") 10)
        (else (string->number first-char))
    )
)

; returns the score of a player's hand
(define (hand-score cards sum)
    (if 
        (zero? (length cards)) sum
        (hand-score (cdr cards) (+ (calc-card-val (car cards)) sum))
    )   
)

; plays a specific round of blackjack with a given deck and empty hand
(define (play-round play-set current-hand current-score)
    (cond
        ; strategy: hit until you have 16 or more, then stay once you reach this
        ((>= current-score 16) current-score)
        (else (play-round (cdr play-set) (cons (car play-set) current-hand) (hand-score current-hand 0)))
    )
)

; conditional tree to see if house or player wins
(define (find-winner player dealer)
    (cond
        ((> player 21) 
            (print "Player busts.")
            (+ 0 0)
        )
        ((> player dealer) 
            (print "Player wins!")
            (+ 1 0)
        )
        (else 
            (print "Dealer wins!")
            (+ 0 0)
        )
    )
)

; play game method that simulates every round of poker
(define (play-poker full-deck iteration num-player-wins)
    (cond
        ;conditions to check when to end game
        ((> iteration 10) num-player-wins)
        ((zero? (length full-deck)) num-player-wins)
        (else  
            ; helper variables which go through full-deck to get a specific hand in the game
            (define dealer-hand (car (car full-deck)))
            (define dealer-score (hand-score dealer-hand 0))
            ; simulates strategy for player (no card counting)
            (define player-score (play-round (cdr (car full-deck)) (list) 0))
            ; prints the board state after player finishes
            (print-player-score player-score)
            (print-dealer-score dealer-score)
            ; checks and prints winner, then recursively calls function with the rest of the deck
            (define result (find-winner player-score dealer-score))
            (play-poker (cdr full-deck) (+ iteration 1) (+ result num-player-wins))
        )
    )
)

; calls the play function and prints the results
(define game-result (play-poker deck 0 0))
(print-final game-result)