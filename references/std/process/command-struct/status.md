# `Command`: `status`

```rust
pub fn status(&mut self) -> Result<ExitStatus>
```

`impl Command`. Stable since 1.0.0.

Executes a command as a child process, waiting for it to finish and
collecting its status.

By default, stdin, stdout and stderr are inherited from the parent.

## Errors

Like [`spawn`](spawn.md), this method returns an [`io::Error`](../../../core/io/error-struct/error-struct.md) if the child
process could not be spawned; see [`spawn`](spawn.md) for the common reasons. It
may also return an error if waiting on the child fails.

Note that this method does **not** return an error if the child runs and
then exits unsuccessfully, or is terminated by a signal. In those cases
it still returns [`Ok`](../../../core/result/result-enum/result-enum.md), and the outcome is reflected in the returned
[`ExitStatus`](../exit-status-struct/exit-status-struct.md).

## Examples

```rust,should_panic
use std::process::Command;

let status = Command::new("/bin/cat")
    .arg("file.txt")
    .status()
    .expect("process should execute successfully");

println!("process finished with: {status}");

assert!(status.success());
```

Source: [`process.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/process.rs#L1176).
