# `std::os::unix::process::ExitStatusExt`: `signal` and `core_dumped`

## `signal`

```rust
fn signal(&self) -> Option<i32>
```

Required. Stable since 1.0.0.

If the process was terminated by a signal, returns that signal.

In other words, if [`WIFSIGNALED`](https://pubs.opengroup.org/onlinepubs/9799919799/functions/wait.html), this returns [`WTERMSIG`](https://pubs.opengroup.org/onlinepubs/9799919799/functions/wait.html). For such a status,
[`ExitStatus::code`](../../../../process/exit-status-struct/code.md) returns `None`:

```rust,ignore
# if cfg!(target_os = "fuchsia") { return; }
use std::os::unix::process::ExitStatusExt;
use std::process::ExitStatus;

let sigterm = 15;
let status = ExitStatus::from_raw(sigterm);
assert_eq!(status.code(), None);
assert_eq!(status.signal(), Some(sigterm));
```

A process that receives a signal may catch and handle it, then exit normally with an
exit code. When that happens, `signal` returns `None`.

Rust does not pass commands through a shell, such as `bash` and `sh`, but it
is possible to do so manually. When invoking a shell, the signal value indicates whether
the top-level shell itself received a terminating signal. If instead a command *within*
an invoked shell receives a terminating signal, many shells convert the signal number
into an exit code by adding 128. For example, a command run under `sh` that receives a
[`SIGTERM`](https://pubs.opengroup.org/onlinepubs/9799919799/utilities/kill.html) canonically causes the shell to report an exit code of `15 + 128`, i.e. `143`.

## `core_dumped`

```rust
fn core_dumped(&self) -> bool
```

Required. Stable since 1.58.0.

If the process was terminated by a signal, says whether it dumped core.

Source: [`process.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/unix/process.rs#L381).
