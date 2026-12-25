# `std::os::unix::fs::FileExt` trait, with its methods

- Open when `read_at` or a sister method is not found because its trait is not in scope, or the trait's stability is in question. [`std::os::unix::fs::FileExt` trait](file-ext-trait.md).
- Open when reading from an offset of a file on Unix without moving its cursor, where fewer bytes may arrive than asked for. [`std::os::unix::fs::FileExt`: `read_at`, `read_vectored_at` and `read_buf_at`](read-at-vectored-and-into-buffer.md).
- Open when a whole buffer must be filled from an offset of a file on Unix, with an error when the file ends early. [`std::os::unix::fs::FileExt`: `read_exact_at` and `read_buf_exact_at`](read-exact-at-and-read-buf-exact-at.md).
- Open when writing at an offset of a file on Unix without moving its cursor, where only part of the data may be written. [`std::os::unix::fs::FileExt`: `write_at` and `write_vectored_at`](write-at-and-write-vectored-at.md).
- Open when a whole buffer must be written at an offset of a file on Unix, retrying partial writes. [`std::os::unix::fs::FileExt`: `write_all_at`](write-all-at.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
