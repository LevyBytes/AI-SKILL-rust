# `std::fs::OpenOptions` struct and its methods

- Open when a first example of the builder is wanted, such as opening a file for reading and writing and creating it when it is missing. [`std::fs::OpenOptions` struct](open-options-struct.md).
- Open when asking what the options are before any of them is set. [`OpenOptions`: `new`](new.md).
- Open when a file must be opened for reading, writing or both without being truncated. [`OpenOptions`: `read` and `write`](read-and-write.md).
- Open when new data must always go to the end of a file, for example a log shared by processes. [`OpenOptions`: `append`](append.md).
- Open when an existing file must be emptied when it is opened for writing. [`OpenOptions`: `truncate`](truncate.md).
- Open when opening should make a missing file, or fail when one already exists. [`OpenOptions`: `create` and `create_new`](create-and-create-new.md).
- Open when opening with chosen options fails and the error kinds, such as `AlreadyExists` or `InvalidInput`, must be understood. [`OpenOptions`: `open`](open.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
