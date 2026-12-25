# `slice`: filling and copying

- Open when setting every element to a cloned value or to values that a closure returns. [`slice`: `fill` and `fill_with`](fill-and-fill-with.md).
- Open when copying elements that are only `Clone` from another slice of the same length. [`slice`: `clone_from_slice`](clone-from-slice.md).
- Open when copying `Copy` elements from another slice of the same length, or explaining the panic for different lengths. [`slice`: `copy_from_slice`](copy-from-slice.md).
- Open when moving a range of `Copy` elements to another position in the same slice, where both ranges may overlap. [`slice`: `copy_within`](copy-within.md).
- Open when exchanging the contents of two slices of the same length, or of two parts of one slice after `split_at_mut`. [`slice`: `swap_with_slice`](swap-with-slice.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
