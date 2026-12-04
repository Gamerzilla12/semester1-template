(defn merge-lists [left right]
  (cond
    (empty? left) right
    (empty? right) left
    (>= (first left) (first right))
    (cons (first left) (merge-lists (rest left) right))
    :else
    (cons (first right) (merge-lists left (rest right)))))

(defn merge-sort [scores]
  (if (<= (count scores) 1)
    scores 
    ; //
    (let [mid (quot (count scores) 2)
          ; scores[:mid] 
          left (subvec (vec scores) 0 mid) 
          ;scores[mid:] 
          right (subvec (vec scores) mid)]
      (vec (merge-lists (merge-sort left) (merge-sort right))))))

(println (merge-sort '(340 820 150 999 430 275)))

(println (merge-sort []))
(println (merge-sort [42]))
(println (merge-sort [3 3 3]))