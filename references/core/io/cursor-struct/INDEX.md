# `std::io::Cursor` struct and its methods

- Open when a `Vec<u8>` or byte slice should be read, written or seeked like a file, as in a test. [`std::io::Cursor` struct](cursor-struct.md).
- Open when a `Vec<u8>` or slice becomes a readable and seekable stream that starts at offset zero. [`Cursor`: `new`](new.md).
- Open when the bytes written to an in-memory stream are needed after or during writing. [`Cursor`: reaching the buffer with `into_inner`, `get_ref` and `get_mut`](into-inner-get-ref-and-get-mut.md).
- Open when code reads or moves the offset of the next read or write in memory. [`Cursor`: `position` and `set_position`](position-and-set-position.md).
- Open when a slice must be divided into the part already read and the part still ahead. [`Cursor`: `split` and `split_mut`](split-and-split-mut.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
