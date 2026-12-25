# `std::fs::DirEntry` struct and its methods

- Open when directory entries are kept after the loop, which holds a file handle open on Unix. [`std::fs::DirEntry` struct](dir-entry-struct.md).
- Open when a listing needs each entry's path, made of the path given to `read_dir` and the file name. [`DirEntry`: `path`](path.md).
- Open when a listing needs sizes or times of its entries, without following symbolic links. [`DirEntry`: `metadata`](metadata.md).
- Open when a listing must tell files from directories, usually without another system call. [`DirEntry`: `file_type`](file-type.md).
- Open when a listing needs only the last component of each entry as an `OsString`. [`DirEntry`: `file_name`](file-name.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
