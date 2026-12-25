# `std::os::unix::fs` module

- Open when code on Unix reads or writes a file at given offsets, for example from several threads that share one `File`. [`std::os::unix::fs::FileExt` trait, with its methods](file-ext-trait/INDEX.md).
- Open when code on any Unix needs the `stat` fields of a file that `fs::Metadata` does not show: inode, owner, mode, links, blocks or raw timestamps. [`std::os::unix::fs::MetadataExt` trait, with its methods](metadata-ext-trait/INDEX.md).
- Open when code on Unix must recognize devices, named pipes or sockets among files. [`std::os::unix::fs::FileTypeExt` trait and its methods](file-type-ext-trait/INDEX.md).
- Open when only the module's path and purpose are wanted, not one of its traits or functions. [`std::os::unix::fs` module](fs-module.md).
- Open when code must read or set Unix permission bits such as `0o755`, for example to make a file executable. [`std::os::unix::fs::PermissionsExt`: `mode`, `set_mode` and `from_mode`](permissions-ext-trait.md).
- Open when a file must be created with given permission bits on Unix, or opened with flags such as `O_NOFOLLOW`. [`std::os::unix::fs::OpenOptionsExt`: `mode` and `custom_flags`](open-options-ext-trait.md).
- Open when a directory listing on Unix needs each entry's inode number from its `dirent` record. [`std::os::unix::fs::DirEntryExt`: `ino`](dir-entry-ext-trait.md).
- Open when sorting or comparing directory entries by name on Unix without allocating an `OsString` for each. [`std::os::unix::fs::DirEntryExt2`: `file_name_ref`](dir-entry-ext2-trait.md).
- Open when new directories on Unix must be created with given permission bits. [`std::os::unix::fs::DirBuilderExt`: `mode`](dir-builder-ext-trait.md).
- Open when code on Unix must create a symbolic link to a file or directory. [`std::os::unix::fs::symlink` function](symlink-function.md).
- Open when changing the user or group that owns a path, an open file or a symbolic link itself. [`std::os::unix::fs`: `chown`, `fchown` and `lchown`](chown-fchown-and-lchown.md).
- Open when the current process should get another root directory, which typically requires privileges. [`std::os::unix::fs::chroot` function](chroot-function.md).
- Open when two processes on Unix should communicate through a named pipe. [`std::os::unix::fs::mkfifo` function](mkfifo-function.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
