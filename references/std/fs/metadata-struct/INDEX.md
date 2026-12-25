# `std::fs::Metadata` struct and its methods

- Open when asking which functions return metadata and what it holds. [`std::fs::Metadata` struct](metadata-struct.md).
- Open when several type tests or a Unix extension such as `is_fifo` need the `FileType` value. [`Metadata`: `file_type`](file-type.md).
- Open when code must act only when a path is a directory. [`Metadata`: `is_dir`](is-dir.md).
- Open when code must act only when a path is a regular file, or special files should still be readable. [`Metadata`: `is_file`](is-file.md).
- Open when a symbolic link must be detected, for example with metadata from `symlink_metadata`. [`Metadata`: `is_symlink`](is-symlink.md).
- Open when reading a file's size in bytes, for example to report progress or reserve a buffer. [`Metadata`: `len`](len.md).
- Open when checking whether a file is read-only, or changing its permissions from the current ones. [`Metadata`: `permissions`](permissions.md).
- Open when comparing when files last changed, for example to rebuild what is out of date. [`Metadata`: `modified`](modified.md).
- Open when asking when a file was last read, which not all platforms keep up to date. [`Metadata`: `accessed`](accessed.md).
- Open when asking when a file was created, which some platforms and filesystems cannot say. [`Metadata`: `created`](created.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
