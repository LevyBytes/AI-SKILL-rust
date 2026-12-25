# `std::os::unix::fs::MetadataExt` trait, with its methods

- Open when `ino` or a sister method is not found because its trait is not in scope, or the trait's stability is in question. [`std::os::unix::fs::MetadataExt` trait](metadata-ext-trait.md).
- Open when code on any Unix must tell whether two paths are the same file, or count its hard links. [`std::os::unix::fs::MetadataExt`: `dev`, `ino` and `nlink`](device-inode-and-link-count.md).
- Open when code on any Unix checks the permission bits, user or group of a file from its metadata. [`std::os::unix::fs::MetadataExt`: `mode`, `uid` and `gid`](mode-and-owner.md).
- Open when code on any Unix must know which device a block or character special file stands for. [`std::os::unix::fs::MetadataExt`: `rdev`](special-file-device-id.md).
- Open when code on any Unix needs a file's length, the number of blocks allocated to it or the block size for I/O. [`std::os::unix::fs::MetadataExt`: `size`, `blksize` and `blocks`](size-and-allocated-blocks.md).
- Open when code on any Unix must read when a file was last accessed, in seconds and nanoseconds. [`std::os::unix::fs::MetadataExt`: `atime` and `atime_nsec`](access-time.md).
- Open when code on any Unix must read when a file was last modified, in seconds and nanoseconds. [`std::os::unix::fs::MetadataExt`: `mtime` and `mtime_nsec`](modification-time.md).
- Open when code on any Unix must read when a file's status last changed, in seconds and nanoseconds. [`std::os::unix::fs::MetadataExt`: `ctime` and `ctime_nsec`](status-change-time.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
