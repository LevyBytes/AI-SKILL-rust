# `VecDeque`: accessing elements

- Open when an element at a position from the front is read or changed, and a bad index should give `None`. [`VecDeque`: reading by index with `get` and `get_mut`](get-and-get-mut.md).
- Open when the head of a deque is read or changed without removing it. [`VecDeque`: the first element with `front` and `front_mut`](front-and-front-mut.md).
- Open when the tail of a deque is read or changed without removing it. [`VecDeque`: the last element with `back` and `back_mut`](back-and-back-mut.md).
- Open when a loop visits all elements front to back and borrows, changes or consumes them. [`VecDeque`: iterating with `iter`, `iter_mut` and `IntoIterator`](iter-iter-mut-and-into-iterator.md).
- Open when elements are processed in bulk although the ring buffer may wrap around. [`VecDeque`: the contents as two slices with `as_slices` and `as_mut_slices`](as-slices-and-as-mut-slices.md).
- Open when only the elements between two indexes are read or changed. [`VecDeque`: iterating over a range with `range` and `range_mut`](range-and-range-mut.md).
- Open when a deque must be sorted, or passed on as one single slice. [`VecDeque`: `make_contiguous`](make-contiguous.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
