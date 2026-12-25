# `std::fs::FileType` struct and its methods

- Open when asking where a `FileType` comes from, or whether two can be compared or hashed. [`std::fs::FileType` struct](file-type-struct.md).
- Open when an entry's type must be tested for a directory; a symbolic link to one does not count. [`FileType`: `is_dir`](is-dir.md).
- Open when an entry's type must be tested for a regular file, or special files such as pipes should still be opened. [`FileType`: `is_file`](is-file.md).
- Open when an entry's type must be tested for a symbolic link, which needs `symlink_metadata`. [`FileType`: `is_symlink`](is-symlink.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
