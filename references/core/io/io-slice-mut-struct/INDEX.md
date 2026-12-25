# `std::io::IoSliceMut` struct and its methods

- Open when one vectored read fills several buffers and they must match `iovec` or `WSABUF`. [`std::io::IoSliceMut` struct](io-slice-mut-struct.md).
- Open when a byte slice is wrapped for a vectored transfer, or when checking which length makes `IoSliceMut::new` panic. [`IoSliceMut`: `new`](new.md).
- Open when a vectored transfer stopped partway and the bytes already handled must be skipped. [`IoSliceMut`: `advance` and `advance_slices`](advance-and-advance-slices.md).
- Open when the wrapped mutable bytes are needed for longer than the wrapper lives. [`IoSliceMut`: `into_slice`](into-slice.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
