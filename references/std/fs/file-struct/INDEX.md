# `std::fs::File` struct and its methods

- Open when a first example of reading or writing a file is wanted, or asking whether `File` buffers and what happens when it is dropped. [`std::fs::File` struct](file-struct.md).
- Open when an existing file should be read, directly or through a `BufReader`. [`File`: `open` and `open_buffered`](open-and-open-buffered.md).
- Open when a file should be written from the start, truncating what is there, directly or through a `BufWriter`. [`File`: `create` and `create_buffered`](create-and-create-buffered.md).
- Open when a file must be created only when nothing exists at the path, without a race. [`File`: `create_new`](create-new.md).
- Open when opening a file needs append, truncate or read and write access without importing `OpenOptions`. [`File`: `options`](options.md).
- Open when several processes use one file and must take turns with exclusive or shared locks. [`File` locking](locking/INDEX.md).
- Open when written data must reach the disk before going on, or errors that dropping a `File` would hide must be seen. [`File`: `sync_all` and `sync_data`](sync-all-and-sync-data.md).
- Open when cutting a file short or extending it with zeros. [`File`: `set_len`](set-len.md).
- Open when asking for the size, times or permissions of a file that is already open. [`File`: `metadata`](metadata.md).
- Open when a second handle to an open file is needed, and both share one cursor position. [`File`: `try_clone`](try-clone.md).
- Open when changing permissions of a file that is already open, for example to make it read-only. [`File`: `set_permissions`](set-permissions.md).
- Open when writing the access or modification time of a file that is already open. [`File`: `set_times` and `set_modified`](set-times-and-set-modified.md).
- Open when asking which system call a read uses, or whether vectored reads are efficient on Unix and Windows. [`File`: its implementation of `Read`](read-implementation.md).
- Open when asking which system call a write uses, or whether `flush` does anything for an unbuffered file. [`File`: its implementation of `Write`](write-implementation.md).
- Open when moving to an offset in a file, or reading its length with `stream_len`. [`File`: its implementation of `Seek`](seek-implementation.md).
- Open when an open file must become a child's output, or be turned into or built from an owned handle or descriptor. [`File`: conversions with `OwnedHandle`, `OwnedFd` and `Stdio`](conversions-with-handles-and-descriptors.md).
- Open when asking whether `&File` can read and write, or a bound such as `AsFd`, `AsHandle` or `IsTerminal` depends on this type. [Traits implemented by `File`](implemented-traits.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
