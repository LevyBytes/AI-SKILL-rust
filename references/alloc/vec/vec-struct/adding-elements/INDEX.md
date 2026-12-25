# `Vec`: adding elements

- Open when a value goes to the end of a vector, and code may need a reference to it afterwards. [`Vec`: appending one element with `push` and `push_mut`](push-and-push-mut.md).
- Open when a value goes in front of existing elements, which shift to the right. [`Vec`: inserting at an index with `insert` and `insert_mut`](insert-and-insert-mut.md).
- Open when an append must never allocate and should hand the value back when no spare capacity is left. [`Vec`: `push_within_capacity`](push-within-capacity.md).
- Open when all elements of another vector move to the end of this one. [`Vec`: `append`](append.md).
- Open when a vector must have an exact number of elements, with new slots filled by a value or a closure. [`Vec`: setting the length with `resize` and `resize_with`](resize-and-resize-with.md).
- Open when the contents of a slice, or of an iterator over references, are copied onto the end of a vector. [`Vec`: appending many elements with `extend_from_slice` and `Extend`](extend-from-slice-and-extend.md).
- Open when a range of a vector is cloned onto its own end. [`Vec`: `extend_from_within`](extend-from-within.md).
- Open when a range of a vector is replaced by the items of an iterator, however many there are. [`Vec`: `splice`](splice.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
