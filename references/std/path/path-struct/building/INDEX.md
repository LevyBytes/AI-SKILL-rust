# `Path`: deriving new paths

- Open when a slash at the end of a path must be detected, added or removed. [`Path`: `has_trailing_sep`, `with_trailing_sep` and `trim_trailing_sep`](trailing-separator.md).
- Open when a new path should be a directory plus a child, and an absolute child would replace the directory. [`Path`: `join`](join.md).
- Open when a sibling of a file in the same directory is needed. [`Path`: `with_file_name`](with-file-name.md).
- Open when deriving a file name by replacing the last suffix, `foo.rs` to `foo.txt`, or by adding one, `foo.rs.txt`. [`Path`: `with_extension` and `with_added_extension`](with-extension-and-with-added-extension.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
