# `repr(align(n))`

`repr(align(n))` (where `n` is a power of two) forces the type to have an
alignment of *at least* `n`.

This enables several tricks, like making sure neighboring elements of an array
never share the same cache line with each other (which may speed up certain
kinds of concurrent code).

This is a modifier on `repr(C)` and `repr(Rust)`. It is incompatible with
`repr(packed)`.

Source: [`other-reprs`](https://doc.rust-lang.org/1.100.1/nomicon/other-reprs.html#repralignn).
