# `std::os::unix` module

- Open when deciding what to import for Unix-only extension methods such as `as_raw_fd`. [`std::os::unix` module and its `prelude`](module-and-prelude.md).
- Open when OS strings on Unix must be converted from or to bytes. [`std::os::unix::ffi` module](ffi/INDEX.md).
- Open when files on Unix need modes, owners, inode data, symbolic links, named pipes or reads at an offset. [`std::os::unix::fs` module](fs/INDEX.md).
- Open when processes on one Unix machine talk over a socket file, or pass descriptors to each other. [`std::os::unix::net` module](net/INDEX.md).
- Open when a process on Unix needs signals, users and groups, `exec`, sessions or the parent's PID. [`std::os::unix::process` module](process/INDEX.md).
- Open when choosing between `RawFd`, `BorrowedFd` and `OwnedFd` in an API, or asking what I/O safety means for `dup`, `mmap` or `/proc/self/mem`. [`std::os::unix::io` module: raw, borrowed and owned file descriptors](raw-borrowed-and-owned-descriptors.md).
- Open when redirecting the process's own stdin, stdout or stderr to another descriptor on Unix. [`std::os::unix::io::StdioExt`: `set_fd`, `replace_fd` and `take_fd`](stdio-ext-trait.md).
- Open when old Unix code names user, group or process ID types from `std`, which are deprecated in favor of the `libc` crate. [`std::os::unix::raw`: `uid_t`, `gid_t` and `pid_t`](uid-gid-and-pid-types.md).
- Open when a Rust thread's `pthread_t` must be passed to a pthread call. [`std::os::unix::thread`: `JoinHandleExt` and `RawPthread`](join-handle-ext-trait.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
