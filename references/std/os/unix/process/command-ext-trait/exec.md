# `std::os::unix::process::CommandExt`: `exec`

```rust
#[must_use]
fn exec(&mut self) -> Error
```

Required. Stable since 1.9.0.

Performs all the required setup by this `Command`, followed by calling
the `execvp` syscall.

On success this function will not return, and otherwise it will return
an error indicating why the exec (or another part of the setup of the
`Command`) failed.

`exec` not returning has the same implications as calling
[`process::exit`](../../../../process/exit-function.md) – no destructors on the current stack or any other
thread’s stack will be run. Therefore, it is recommended to only call
`exec` at a point where it is fine to not run any destructors. Note,
that the `execvp` syscall independently guarantees that all memory is
freed and all file descriptors with the `CLOEXEC` option (set by default
on all file descriptors opened by the standard library) are closed.

This function, unlike `spawn`, will **not** `fork` the process to create
a new child. Like spawn, however, the default behavior for the stdio
descriptors will be to inherit them from the current process.

## Notes

The process may be in a "broken state" if this function returns in
error. For example the working directory, environment variables, signal
handling settings, various user/group information, or aspects of stdio
file descriptors may have changed. If a "transactional spawn" is
required to gracefully handle errors it is recommended to use the
cross-platform `spawn` instead.

Source: [`process.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/unix/process.rs#L163).
