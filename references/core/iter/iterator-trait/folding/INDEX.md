# `Iterator`: folding to one value

- Open when the number of items is found by walking through them. [`Iterator`: `count`](count.md).
- Open when only the final item matters and the rest may be consumed. [`Iterator`: `last`](last.md).
- Open when a closure with side effects ends a long chain in place of a `for` loop. [`Iterator`: `for_each`](for-each.md).
- Open when accumulation can fail or stop early, for example on overflow with `checked_add`. [`Iterator`: `try_fold`](try-fold.md).
- Open when a side effect may fail or ask to stop, and the loop should end there. [`Iterator`: `try_for_each`](try-for-each.md).
- Open when an accumulator with a starting value is updated by every item, or an own iterator could do that faster. [`Iterator`: `fold`](fold-and-note-to-implementors.md).
- Open when the order in which the accumulator is combined is unclear, or a loop should be rewritten. [`Iterator::fold`: step by step and compared with a `for` loop](fold-worked-steps-and-loop-comparison.md).
- Open when items are combined pairwise with the first one as the starting value. [`Iterator`: `reduce`](reduce.md).
- Open when items are combined pairwise and a step may fail. [`Iterator`: `try_reduce`](try-reduce.md).
- Open when the largest or smallest item is wanted, floats need a workaround or ties matter. [`Iterator`: `max` and `min`](max-and-min.md).
- Open when the extreme item is decided by a derived key or a custom comparison. [`Iterator`: `max_by`, `max_by_key`, `min_by` and `min_by_key`](max-by-min-by-and-by-key.md).
- Open when all numbers are added or multiplied, with the result type written out. [`Iterator`: `sum` and `product`](sum-and-product.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
