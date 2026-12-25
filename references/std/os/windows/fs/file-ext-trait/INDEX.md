# `std::os::windows::fs::FileExt` trait, with its methods

- Open when `seek_read` or a sister method is not found because its trait is not in scope, or the trait's stability is in question. [`std::os::windows::fs::FileExt` trait](file-ext-trait.md).
- Open when reading from an offset of a file on Windows, which also moves the cursor and may return fewer bytes than asked for. [`std::os::windows::fs::FileExt`: `seek_read` and `seek_read_buf`](seek-read-and-seek-read-buf.md).
- Open when a whole buffer must be filled from an offset of a file on Windows, with an error when the file ends early. [`std::os::windows::fs::FileExt`: `seek_read_exact`](seek-read-exact.md).
- Open when writing at an offset of a file on Windows, where only part of the data may be written. [`std::os::windows::fs::FileExt`: `seek_write`](seek-write.md).
- Open when a whole buffer must be written at an offset of a file on Windows, retrying partial writes. [`std::os::windows::fs::FileExt`: `seek_write_all`](seek-write-all.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
