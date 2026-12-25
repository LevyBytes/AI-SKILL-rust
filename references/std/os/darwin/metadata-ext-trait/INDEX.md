# `std::os::darwin::fs::MetadataExt` trait, with its methods

- Open when `st_ino` or a sister method is not found because its trait is not in scope, or the trait's stability is in question. [`std::os::darwin::fs::MetadataExt` trait](metadata-ext-trait.md).
- Open when code on Apple systems asks which file this is, who owns it or how much space it takes. [`std::os::darwin::fs::MetadataExt`: `st_dev`, `st_ino`, `st_nlink`, `st_mode`, `st_uid`, `st_gid`, `st_rdev`, `st_size`, `st_blksize` and `st_blocks`](device-inode-owner-and-size.md).
- Open when code on Apple systems reads a file's time stamps in seconds and nanoseconds. [`std::os::darwin::fs::MetadataExt`: `st_atime`, `st_mtime`, `st_ctime` and `st_birthtime` with their `_nsec` forms](access-modification-change-and-creation-time.md).
- Open when code on Apple systems reads file flags such as hidden or immutable, or wants the whole `stat` record. [`std::os::darwin::fs::MetadataExt`: `st_flags`, `st_gen`, `st_lspare` and `as_raw_stat`](flags-generation-spare-and-as-raw-stat.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
