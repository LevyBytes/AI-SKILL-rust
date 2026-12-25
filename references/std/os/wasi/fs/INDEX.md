# `std::os::wasi::fs` module

- Open when code on WASI reads or writes a file at given offsets, for example from several threads that share one `File`. [`std::os::wasi::fs::FileExt` trait, with its methods](file-ext-trait/INDEX.md).
- Open when code for WASI opens a file with flags of its own, reads the inode of a directory entry or creates a symbolic link. [`std::os::wasi::fs`: `OpenOptionsExt::custom_flags`, `DirEntryExt::ino` and `symlink_path`](open-options-dir-entry-and-symlink-path.md).
- Open when code for WASI reads the device, inode or link count of a file, or recognizes devices and sockets. [`std::os::wasi::fs`: `MetadataExt` and `FileTypeExt`](metadata-and-file-type-traits.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
