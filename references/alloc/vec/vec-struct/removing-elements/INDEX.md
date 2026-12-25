# `Vec`: removing elements

- Open when a vector should keep only its first elements. [`Vec`: `truncate`](truncate.md).
- Open when one element is removed in constant time and the order of the rest does not matter. [`Vec`: `swap_remove`](swap-remove.md).
- Open when one element is taken out, the order of the rest must hold, and a bad index should panic or give `None`. [`Vec`: removing at an index with `remove` and `try_remove`](remove-and-try-remove.md).
- Open when elements that fail a test are dropped, and the test may need to change the ones it keeps. [`Vec`: filtering in place with `retain` and `retain_mut`](retain-and-retain-mut.md).
- Open when neighbors that are equal, or that share a key, should be reduced to the first one, for example after sorting. [`Vec`: dropping consecutive duplicates with `dedup` and `dedup_by_key`](dedup-and-dedup-by-key.md).
- Open when neighbors are duplicates by a custom comparison of two elements and only the first should stay. [`Vec`: `dedup_by`](dedup-by.md).
- Open when a vector is used as a stack, or its end is taken off only when it passes a test. [`Vec`: removing the last element with `pop` and `pop_if`](pop-and-pop-if.md).
- Open when a range of elements is removed in bulk and consumed through an iterator. [`Vec`: `drain`](drain.md).
- Open when every element of a vector is dropped at once but its capacity should stay. [`Vec`: `clear`](clear.md).
- Open when a vector is divided at an index and the tail becomes a vector of its own. [`Vec`: `split_off`](split-off.md).
- Open when the elements of a range that match a closure are removed and handed over by an iterator. [`Vec`: `extract_if`](extract-if.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
