# `Child`: `wait_with_output`

```rust
pub fn wait_with_output(self) -> Result<Output>
```

`impl Child`. Stable since 1.0.0.

Simultaneously waits for the child to exit and collect all remaining
output on the stdout/stderr handles, returning an `Output`
instance.

The stdin handle to the child process, if any, will be closed
before waiting. This helps avoid deadlock: it ensures that the
child does not block waiting for input from the parent, while
the parent waits for the child to exit.

By default, stdin, stdout and stderr are inherited from the parent.
In order to capture the output into this `Result<Output>` it is
necessary to create new pipes between parent and child. Use
`stdout(Stdio::piped())` or `stderr(Stdio::piped())`, respectively.

## Examples

```rust,should_panic
use std::process::{Command, Stdio};

let child = Command::new("/bin/cat")
    .arg("file.txt")
    .stdout(Stdio::piped())
    .spawn()
    .expect("child should spawn");

let output = child
    .wait_with_output()
    .expect("wait_with_output on child should succeed");

assert!(output.status.success());
```

Source: [`process.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/process.rs#L2472).
