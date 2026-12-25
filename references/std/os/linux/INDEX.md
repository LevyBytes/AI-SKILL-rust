# `std::os::linux` module

- Open when code on Linux needs the `stat` fields of a file that `fs::Metadata` does not show: inode, owner, mode, links, blocks or raw timestamps. [`std::os::linux::fs::MetadataExt` trait, with its methods](metadata-ext-trait/INDEX.md).
- Open when a socket on Linux needs an abstract name, sender credentials or eager acknowledgements. [`std::os::linux::net` module](net/INDEX.md).
- Open when a child on Linux should be controlled through a process descriptor. [`std::os::linux::process` module](process/INDEX.md).
- Open when checking what the Linux-only parts of `std` are for and which target they need. [`std::os::linux` and `std::os::linux::fs` modules](linux-and-fs-modules.md).
- Open when old Linux code names `dev_t`, `mode_t`, `pthread_t`, `blkcnt_t`, `blksize_t`, `ino_t`, `nlink_t` or `off_t` from `std` and their integer types matter. [`std::os::linux::raw`: the type aliases from `dev_t` to `time_t`](raw-type-aliases.md).
- Open when reading the fields of the raw structure that `as_raw_stat` returns on Linux. [`std::os::linux::raw::stat` struct](stat-struct.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
