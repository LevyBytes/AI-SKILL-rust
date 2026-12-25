# `std::io::BorrowedCursor` struct and its methods

- Open when learning the two ways of writing into the unfilled part of a `BorrowedBuf`. [`std::io::BorrowedCursor` struct](borrowed-cursor-struct.md).
- Open when a cursor is passed to a helper function and still needed afterwards. [`BorrowedCursor`: `reborrow`](reborrow.md).
- Open when a reader checks how much room is left or how much it has put in. [`BorrowedCursor`: `capacity` and `written`](capacity-and-written.md).
- Open when the unfilled bytes must count as initialized before they are handed out as an ordinary slice. [`BorrowedCursor`: `is_init`, `set_init` and `ensure_init`](is-init-set-init-and-ensure-init.md).
- Open when code fills the memory directly and must then move the cursor past the new elements. [`BorrowedCursor`: writing in place with `as_mut`, `advance` and `advance_checked`](as-mut-advance-and-advance-checked.md).
- Open when a slice is copied into the free part of the buffer. [`BorrowedCursor`: `append`](append.md).
- Open when the remaining room is needed as a buffer of its own. [`BorrowedCursor`: back to a `BorrowedBuf` with `with_unfilled_buf` and `From`](with-unfilled-buf-and-from.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
