# `std::pin::UnsafePinned` struct and its methods

- Open when a self-referential type must keep pointers valid while a `&mut` to the whole value exists. [`std::pin::UnsafePinned` struct and why it is not `Unpin`](unsafe-pinned-struct.md).
- Open when a value goes into the wrapper or is taken back out. [`UnsafePinned`: `new`, `Default`, `From` and `into_inner`](creating-and-into-inner.md).
- Open when an exclusive reference to the wrapper must become a raw pointer to its contents. [`UnsafePinned`: `get_mut_pinned` and `get_mut_unchecked`](get-mut-pinned-and-get-mut-unchecked.md).
- Open when a pointer to the contents is taken from a shared reference or from a raw pointer to the wrapper. [`UnsafePinned`: `get`, `raw_get` and `raw_get_mut`](get-raw-get-and-raw-get-mut.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
