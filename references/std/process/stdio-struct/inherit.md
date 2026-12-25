# `Stdio`: `inherit`

```rust
#[must_use]
pub fn inherit() -> Stdio
```

`impl Stdio`. Stable since 1.0.0.

The child inherits from the corresponding parent descriptor.

## Examples

With stdout:

```rust,no_run
use std::process::{Command, Stdio};

let output = Command::new("echo")
    .arg("Hello, world!")
    .stdout(Stdio::inherit())
    .output()
    .expect("process should execute successfully");

assert_eq!(String::from_utf8_lossy(&output.stdout), "");
// "Hello, world!" echoed to console
```

With stdin:

```rust,no_run
use std::process::{Command, Stdio};
use std::io::{self, Write};

let output = Command::new("rev")
    .stdin(Stdio::inherit())
    .stdout(Stdio::piped())
    .output()?;

print!("You piped in the reverse of: ");
io::stdout().write_all(&output.stdout)?;
# io::Result::Ok(())
```

Source: [`process.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/process.rs#L1635).
