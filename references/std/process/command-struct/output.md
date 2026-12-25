# `Command`: `output`

```rust
pub fn output(&mut self) -> Result<Output>
```

`impl Command`. Stable since 1.0.0.

Executes the command as a child process, waiting for it to finish and
collecting all of its output.

By default, stdout and stderr are captured (and used to provide the
resulting output). Stdin is not inherited from the parent and any
attempt by the child process to read from the stdin stream will result
in the stream immediately closing.

## Errors

Like [`spawn`](spawn.md), this method returns an [`io::Error`](../../../core/io/error-struct/error-struct.md) if the child
process could not be spawned; see [`spawn`](spawn.md) for the common reasons. It
may also return an error if reading the child's output or waiting on the
child fails.

Note that this method does **not** return an error if the child runs and
then exits unsuccessfully, or is terminated by a signal. In those cases
it still returns [`Ok`](../../../core/result/result-enum/result-enum.md), and the outcome is reflected in the
[`ExitStatus`](../exit-status-struct/exit-status-struct.md) stored in the returned [`Output`](../output-struct.md).

## Examples

```rust,should_panic
use std::process::Command;
use std::io::{self, Write};
let output = Command::new("/bin/cat")
    .arg("file.txt")
    .output()?;

println!("status: {}", output.status);
io::stdout().write_all(&output.stdout)?;
io::stderr().write_all(&output.stderr)?;

assert!(output.status.success());
# io::Result::Ok(())
```

Source: [`process.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/process.rs#L1138).
