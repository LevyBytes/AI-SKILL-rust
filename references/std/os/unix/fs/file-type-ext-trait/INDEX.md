# `std::os::unix::fs::FileTypeExt` trait and its methods

- Open when `is_fifo` or a sister method is not found on `FileType` because its trait is not in scope. [`std::os::unix::fs::FileTypeExt` trait](file-type-ext-trait.md).
- Open when code on Unix must recognize block and character device files. [`std::os::unix::fs::FileTypeExt`: `is_block_device` and `is_char_device`](is-block-device-and-is-char-device.md).
- Open when code on Unix must recognize a named pipe. [`std::os::unix::fs::FileTypeExt`: `is_fifo`](is-fifo.md).
- Open when code on Unix must recognize a socket file. [`std::os::unix::fs::FileTypeExt`: `is_socket`](is-socket.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
