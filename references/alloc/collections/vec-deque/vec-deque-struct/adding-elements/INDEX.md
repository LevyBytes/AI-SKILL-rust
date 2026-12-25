# `VecDeque`: adding elements

- Open when a value is queued behind all others in a deque, and code may need a reference to it. [`VecDeque`: adding at the back with `push_back` and `push_back_mut`](push-back-and-push-back-mut.md).
- Open when a value goes before all others in a deque, and code may need a reference to it. [`VecDeque`: adding at the front with `push_front` and `push_front_mut`](push-front-and-push-front-mut.md).
- Open when a value goes between existing elements of a deque. [`VecDeque`: inserting at an index with `insert` and `insert_mut`](insert-and-insert-mut.md).
- Open when all elements of another deque move to the back of this one. [`VecDeque`: `append`](append.md).
- Open when a range of a deque is replaced by the items of an iterator, however many there are. [`VecDeque`: `splice`](splice.md).
- Open when an iterator's items go to the front, in their own order or reversed as repeated `push_front` would do. [`VecDeque`: adding many elements in front with `prepend` and `extend_front`](prepend-and-extend-front.md).
- Open when a deque must have an exact number of elements, with new slots filled by a value or a closure. [`VecDeque`: setting the length with `resize` and `resize_with`](resize-and-resize-with.md).
- Open when a part of a deque is cloned onto its own back or front. [`VecDeque`: repeating a range with `extend_from_within` and `prepend_from_within`](extend-from-within-and-prepend-from-within.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
