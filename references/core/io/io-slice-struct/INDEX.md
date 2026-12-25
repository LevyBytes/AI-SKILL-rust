# `std::io::IoSlice` struct and its methods

- Open when several buffers go out in one vectored write and must match `iovec` or `WSABUF`. [`std::io::IoSlice` struct](io-slice-struct.md).
- Open when a byte slice is wrapped for a vectored transfer, or when checking which length makes `IoSlice::new` panic. [`IoSlice`: `new`](new.md).
- Open when a vectored transfer stopped partway and the bytes already handled must be skipped. [`IoSlice`: `advance` and `advance_slices`](advance-and-advance-slices.md).
- Open when the wrapped bytes are needed for longer than the wrapper lives. [`IoSlice`: `as_slice`](as-slice.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
