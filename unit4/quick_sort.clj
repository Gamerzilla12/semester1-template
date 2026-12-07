(defn quicksort [scores]
  ;if len(scores) <= 1: 
  (if (<= (count scores) 1)
    scores
    ; else:
    ; pivot = scores[len(scores) // 2] 
    (let [pivot (nth scores (quot (count scores) 2))
          ; higher = [x for x in scores if x > pivot]
          higher (filter #(> % pivot) scores)
          ; equal = [x for x in scores if x == pivot] 
          equal (filter #(= % pivot) scores)
          ; lower = [x for x in scores if x < pivot]
          lower (filter #(< % pivot) scores)]
      ; return quicksort(higher) + equal + quicksort(lower) 
      (concat (quicksort higher) equal (quicksort lower)))))

(println (quicksort [340 820 150 999 430 275]))