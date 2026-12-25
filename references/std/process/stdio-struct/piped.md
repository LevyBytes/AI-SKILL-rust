# `Stdio`: `piped`

```rust
#[must_use]
pub fn piped() -> Stdio
```

`impl Stdio`. Stable since 1.0.0.

A new pipe should be arranged to connect the parent and child processes.

## Examples

With stdout:

```rust,no_run
use std::process::{Command, Stdio};

let output = Command::new("echo")
    .arg("Hello, world!")
    .stdout(Stdio::piped())
    .output()
    .expect("process should execute successfully");

assert_eq!(String::from_utf8_lossy(&output.stdout), "Hello, world!\n");
// Nothing echoed to console
```

With stdin:

```rust,no_run
use std::io::Write;
use std::process::{Command, Stdio};

let mut child = Command::new("rev")
    .stdin(Stdio::piped())
    .stdout(Stdio::piped())
    .spawn()
    .expect("rev command should start");

let mut stdin = child.stdin.take().expect("child stdin should be retrievable");
std::thread::spawn(move || {
    stdin.write_all("Hello, world!".as_bytes()).expect("writing to child stdin should succeed");
});

let output = child.wait_with_output().expect("child stdout should be able to be read");
assert_eq!(String::from_utf8_lossy(&output.stdout), "!dlrow ,olleH");
```

Writing more than a pipe buffer's worth of input to stdin without also reading
stdout and stderr at the same time may cause a deadlock.
This is an issue when running any program that doesn't guarantee that it reads
its entire stdin before writing more than a pipe buffer's worth of output.
The size of a pipe buffer varies on different targets.

Source: [`process.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/process.rs#L1595).
