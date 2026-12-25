# `std::os::unix::process::ExitStatusExt`: `stopped_signal` and `continued`

## `stopped_signal`

```rust
fn stopped_signal(&self) -> Option<i32>
```

Required. Stable since 1.58.0.

If the process was stopped by a signal, returns that signal.

In other words, if [`WIFSTOPPED`](https://pubs.opengroup.org/onlinepubs/9799919799/functions/wait.html), this returns [`WSTOPSIG`](https://pubs.opengroup.org/onlinepubs/9799919799/functions/wait.html).  This is only possible if the status came from
a [`wait`](https://pubs.opengroup.org/onlinepubs/9799919799/functions/wait.html) system call which was passed [`WUNTRACED`](https://pubs.opengroup.org/onlinepubs/9799919799/functions/wait.html), and was then converted into an [`ExitStatus`](../../../../process/exit-status-struct/exit-status-struct.md).

## `continued`

```rust
fn continued(&self) -> bool
```

Required. Stable since 1.58.0.

Whether the process was continued from a stopped status.

I.e. [`WIFCONTINUED`](https://pubs.opengroup.org/onlinepubs/9799919799/functions/wait.html).  This is only possible if the status came from a [`wait`](https://pubs.opengroup.org/onlinepubs/9799919799/functions/wait.html) system call
which was passed [`WCONTINUED`](https://pubs.opengroup.org/onlinepubs/9799919799/functions/wait.html), and was then converted into an [`ExitStatus`](../../../../process/exit-status-struct/exit-status-struct.md).

Source: [`process.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/unix/process.rs#L394).
