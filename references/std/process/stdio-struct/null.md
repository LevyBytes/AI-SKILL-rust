# `Stdio`: `null`

```rust
#[must_use]
pub fn null() -> Stdio
```

`impl Stdio`. Stable since 1.0.0.

This stream will be ignored. This is the equivalent of attaching the
stream to `/dev/null`.

## Examples

With stdout:

```rust,no_run
use std::process::{Command, Stdio};

let output = Command::new("echo")
    .arg("Hello, world!")
    .stdout(Stdio::null())
    .output()
    .expect("process should execute successfully");

assert_eq!(String::from_utf8_lossy(&output.stdout), "");
// Nothing echoed to console
```

With stdin:

```rust,no_run
use std::process::{Command, Stdio};

let output = Command::new("rev")
    .stdin(Stdio::null())
    .stdout(Stdio::piped())
    .output()
    .expect("process should execute successfully");

assert_eq!(String::from_utf8_lossy(&output.stdout), "");
// Ignores any piped-in input
```

Source: [`process.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/process.rs#L1675).
