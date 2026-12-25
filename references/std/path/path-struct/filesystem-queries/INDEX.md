# `Path`: asking the filesystem

- Open when asking for the size, times or type of the file at a path, with or without following a symbolic link. [`Path`: `metadata` and `symlink_metadata`](metadata-and-symlink-metadata.md).
- Open when finding out where a symbolic link points. [`Path`: `read_link`](read-link.md).
- Open when listing the entries of the directory at a path. [`Path`: `read_dir`](read-dir.md).
- Open when testing whether something is at a path, and whether a permission error should count as missing. [`Path`: `exists` and `try_exists`](exists-and-try-exists.md).
- Open when a path must lead to a regular file, and `false` may also hide an error. [`Path`: `is_file`](is-file.md).
- Open when a path must lead to a directory, and `false` may also hide an error. [`Path`: `is_dir`](is-dir.md).
- Open when a path itself must be a symbolic link, even a broken one. [`Path`: `is_symlink`](is-symlink.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
