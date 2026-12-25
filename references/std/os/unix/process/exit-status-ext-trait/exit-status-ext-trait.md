# `std::os::unix::process::ExitStatusExt` trait: wait status and exit status

`std::os::unix::process::ExitStatusExt`.

```rust
pub trait ExitStatusExt
```

Stable since 1.0.0.

Unix-specific extensions to [`ExitStatus`](../../../../process/exit-status-struct/exit-status-struct.md) and [`ExitStatusError`](../../../../process/exit-status-error-struct/exit-status-error-struct.md).

On Unix, [`ExitStatus`](../../../../process/exit-status-struct/exit-status-struct.md) **does not necessarily represent an exit status**, as
passed to the `_exit` system call or returned by
[`ExitStatus::code()`](../../../../process/exit-status-struct/code.md).  It represents **any wait status**
as returned by one of the [`wait`](https://pubs.opengroup.org/onlinepubs/9799919799/functions/wait.html) family of system
calls.

A Unix wait status (a Rust [`ExitStatus`](../../../../process/exit-status-struct/exit-status-struct.md)) can represent a Unix exit status, but can also
represent other kinds of process event.

Source: [`process.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/unix/process.rs#L291).
