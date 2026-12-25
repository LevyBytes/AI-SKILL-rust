# `std::os::unix::process::CommandExt`: `process_group` and `setsid`

## `process_group`

```rust
fn process_group(&mut self, pgroup: i32) -> &mut Command
```

Required. Stable since 1.64.0.

Sets the process group ID (PGID) of the child process. Equivalent to a
`setpgid` call in the child process, but may be more efficient.

Process groups determine which processes receive signals.

### Examples

Pressing Ctrl-C in a terminal will send SIGINT to all processes in
the current foreground process group. By spawning the `sleep`
subprocess in a new process group, it will not receive SIGINT from the
terminal.

The parent process could install a signal handler and manage the
subprocess on its own terms.

A process group ID of 0 will use the process ID as the PGID.

```rust,ignore
use std::process::Command;
use std::os::unix::process::CommandExt;

Command::new("sleep")
    .arg("10")
    .process_group(0)
    .spawn()?
    .wait()?;
#
# Ok::<_, Box<dyn std::error::Error>>(())
```

## `setsid`

```rust
fn setsid(&mut self, setsid: bool) -> &mut Command
```

Required. Nightly-only: `process_setsid`.

Source: [`process.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/unix/process.rs#L205).
