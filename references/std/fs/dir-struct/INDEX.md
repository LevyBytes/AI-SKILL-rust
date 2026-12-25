# `std::fs::Dir` struct and its methods

- Open when a first example of opening a file through a directory handle is wanted, or which platforms protect against races. [`std::fs::Dir` struct](dir-struct.md).
- Open when getting a handle to a directory by path, with default or chosen `OpenOptions`. [`std::fs::Dir`: `open` and `open_with`](open-and-open-with.md).
- Open when a directory only needs to be passed through to reach its children, with the fewest permissions. [`std::fs::Dir`: `open_for_traversal`](open-for-traversal.md).
- Open when asking for the times or permissions of a directory that is already open. [`std::fs::Dir`: `metadata`](metadata.md).
- Open when opening or creating a file inside an open directory, safe from the directory being moved. [`std::fs::Dir`: `open_file` and `open_file_with`](open-file-and-open-file-with.md).
- Open when deleting a file inside an open directory. [`std::fs::Dir`: `remove_file`](remove-file.md).
- Open when moving a file or directory from one open directory to another. [`std::fs::Dir`: `rename`](rename.md).
- Open when making a subdirectory inside an open directory. [`std::fs::Dir`: `create_dir`](create-dir.md).
- Open when opening a subdirectory of an open directory, for example to walk a tree by handles. [`std::fs::Dir`: `open_dir` and `open_dir_with`](open-dir-and-open-dir-with.md).
- Open when deleting an empty subdirectory inside an open directory. [`std::fs::Dir`: `remove_dir`](remove-dir.md).
- Open when two owners need the same open directory. [`std::fs::Dir`: `try_clone`](try-clone.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
