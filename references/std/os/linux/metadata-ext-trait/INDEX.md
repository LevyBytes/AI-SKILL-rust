# `std::os::linux::fs::MetadataExt` trait, with its methods

- Open when `st_ino` or a sister method is not found because its trait is not in scope, or the trait's stability is in question. [`std::os::linux::fs::MetadataExt` trait](metadata-ext-trait.md).
- Open when code on Linux must tell whether two paths are the same file, or count its hard links. [`std::os::linux::fs::MetadataExt`: `st_dev`, `st_ino` and `st_nlink`](device-inode-and-link-count.md).
- Open when code on Linux checks the permission bits, user or group of a file from its metadata. [`std::os::linux::fs::MetadataExt`: `st_mode`, `st_uid` and `st_gid`](mode-and-owner.md).
- Open when code on Linux must know which device a block or character special file stands for. [`std::os::linux::fs::MetadataExt`: `st_rdev`](special-file-device-id.md).
- Open when code on Linux needs a file's length, the number of blocks allocated to it or the block size for I/O. [`std::os::linux::fs::MetadataExt`: `st_size`, `st_blksize` and `st_blocks`](size-and-allocated-blocks.md).
- Open when code on Linux must read when a file was last accessed, in seconds and nanoseconds. [`std::os::linux::fs::MetadataExt`: `st_atime` and `st_atime_nsec`](access-time.md).
- Open when code on Linux must read when a file was last modified, in seconds and nanoseconds. [`std::os::linux::fs::MetadataExt`: `st_mtime` and `st_mtime_nsec`](modification-time.md).
- Open when code on Linux must read when a file's status last changed, in seconds and nanoseconds. [`std::os::linux::fs::MetadataExt`: `st_ctime` and `st_ctime_nsec`](status-change-time.md).
- Open when old code on Linux takes the whole `stat` structure from metadata, a deprecated call. [`std::os::linux::fs::MetadataExt`: `as_raw_stat`](as-raw-stat.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
