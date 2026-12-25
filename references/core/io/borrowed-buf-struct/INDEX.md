# `std::io::BorrowedBuf` struct and its methods

- Open when data should be read into memory that was not initialized first. [`std::io::BorrowedBuf` struct](borrowed-buf-struct.md).
- Open when asking how much a read buffer holds and how much of it is initialized, or handing its free part to a reader. [`BorrowedBuf`: `capacity`, `len`, `is_init`, `set_init` and `unfilled`](capacity-len-init-state-and-unfilled.md).
- Open when reading the bytes a reader has produced so far, or emptying the buffer for the next read. [`BorrowedBuf`: the filled part with `filled`, `filled_mut`, `into_filled`, `into_filled_mut` and `clear`](filled-part-and-clear.md).
- Open when initialized or uninitialized memory should be filled step by step by a reader. [`BorrowedBuf`: `From` a slice, an uninitialized slice or a `BorrowedCursor`](from-slices-and-cursors.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
