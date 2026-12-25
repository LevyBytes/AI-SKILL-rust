# `ExitStatus`: `code`

```rust
#[must_use]
pub fn code(&self) -> Option<i32>
```

`impl ExitStatus`. Stable since 1.0.0.

Returns the exit code of the process, if any.

In Unix terms the return value is the **exit status**: the value passed to `exit`, if the
process finished by calling `exit`.  Note that on Unix the exit status is truncated to 8
bits, and that values that didn't come from a program's call to `exit` may be invented by the
runtime system (often, for example, 255, 254, 127 or 126).

On Unix, this will return `None` if the process was terminated by a signal.
[`ExitStatusExt`](../../os/unix/process/exit-status-ext-trait/exit-status-ext-trait.md) is an
extension trait for extracting any such signal, and other details, from the `ExitStatus`.

## Examples

```rust,no_run
use std::process::Command;

let status = Command::new("mkdir")
    .arg("projects")
    .status()
    .expect("mkdir command should execute successfully");

match status.code() {
    Some(code) => println!("Exited with status code: {code}"),
    None => println!("Process terminated by signal")
}
```

Source: [`process.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/process.rs#L2018).
