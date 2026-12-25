# `Child`: `kill`

```rust
pub fn kill(&mut self) -> Result<()>
```

`impl Child`. Stable since 1.0.0.

Forces the child process to exit. If the child has already exited, `Ok(())`
is returned.

The mapping to [`ErrorKind`](../../../core/io/error-kind-enum/error-kind-enum.md)s is not part of the compatibility contract of the function.

This is equivalent to sending a SIGKILL on Unix platforms.

## Examples

```rust,no_run
use std::process::Command;

let mut command = Command::new("yes");
if let Ok(mut child) = command.spawn() {
    child.kill().expect("process should be killed");
} else {
    println!("yes command didn't start");
}
```

Source: [`process.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/process.rs#L2348).
