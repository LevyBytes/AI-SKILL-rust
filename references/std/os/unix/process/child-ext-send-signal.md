# `std::os::unix::process::ChildExt`: `send_signal`

## `std::os::unix::process::ChildExt` trait

```rust
pub trait ChildExt
```

`std::os::unix::process::ChildExt`.

Nightly-only: `unix_send_signal`.

## `send_signal`

```rust
fn send_signal(&self, signal: i32) -> Result<()>
```

Required. Nightly-only: `unix_send_signal`.

Sends a signal to a child process.

### Errors

This function will return an error if the signal is invalid. The integer values associated
with signals are implementation-specific, so it's encouraged to use a crate that provides
posix bindings.

### Examples

```rust,ignore
#![feature(unix_send_signal)]

use std::{io, os::unix::process::ChildExt, process::{Command, Stdio}};

use libc::SIGTERM;

fn main() -> io::Result<()> {
    # if cfg!(not(all(target_vendor = "apple", not(target_os = "macos")))) {
    let child = Command::new("cat").stdin(Stdio::piped()).spawn()?;
    child.send_signal(SIGTERM)?;
    # }
    Ok(())
}
```

Source: [`process.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/unix/process.rs#L471).
