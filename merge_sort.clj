(defn merge-lists [left right]
  (cond
    (empty? left) right
    (empty? right) left
    (>= (first left) (first right))
    (cons (first left) (merge-lists (rest left) right))
    :else
    (cons (first right) (merge-lists left (rest right)))))

(println (merge-lists '(9 5 2) '(8 6 1)))
;(cons 9 (merge-lists '(5 2) '(8 6 1)))
;        (cons 8 (merge-lists '(5 2) '(6 1)))
;                (cons 6 (merge-lists '(5 2) '(1)))
;                        (cons 5 (merge-lists '(2) '(1)))
;                                (cons 2 (merge-lists '() '(1)))
;                                        '(1)
;                                '(2 1)
;                        '(5 2 1)
;                '(6 5 2 1)
;        '(8 6 5 2 1)
;'(9 8 6 5 2 1)