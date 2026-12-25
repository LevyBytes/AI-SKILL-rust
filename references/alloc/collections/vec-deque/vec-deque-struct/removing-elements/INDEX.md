# `VecDeque`: removing elements

- Open when a deque is used as a queue or stack and the next value is taken. [`VecDeque`: removing from the ends with `pop_front` and `pop_back`](pop-front-and-pop-back.md).
- Open when the element at either end is taken only when it passes a test. [`VecDeque`: conditional removal with `pop_front_if` and `pop_back_if`](pop-front-if-and-pop-back-if.md).
- Open when one element in the middle is taken out and the order of the rest must hold. [`VecDeque`: `remove`](remove.md).
- Open when one element at an index is taken out and the order of the rest does not matter. [`VecDeque`: constant-time removal with `swap_remove_front` and `swap_remove_back`](swap-remove-front-and-swap-remove-back.md).
- Open when every element of a deque is dropped at once. [`VecDeque`: `clear`](clear.md).
- Open when the elements of a range that match a closure are removed and handed over by an iterator. [`VecDeque`: `extract_if`](extract-if.md).
- Open when only the first, the last or a middle run of elements should stay. [`VecDeque`: shortening with `truncate`, `retain_back` and `truncate_to_range`](truncate-retain-back-and-truncate-to-range.md).
- Open when a range of elements is removed in bulk and consumed through an iterator. [`VecDeque`: `drain`](drain.md).
- Open when a deque is divided at an index and the tail becomes a deque of its own. [`VecDeque`: `split_off`](split-off.md).
- Open when elements that fail a test are dropped, and the test may need to change the ones it keeps. [`VecDeque`: filtering in place with `retain` and `retain_mut`](retain-and-retain-mut.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
