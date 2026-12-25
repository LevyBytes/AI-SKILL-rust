# `ExitStatus`: `success` and `exit_ok`

## `success`

```rust
#[must_use]
pub fn success(&self) -> bool
```

`impl ExitStatus`. Stable since 1.0.0.

Was termination successful? Signal termination is not considered a
success, and success is defined as a zero exit status.

### Examples

```rust,no_run
use std::process::Command;

let status = Command::new("mkdir")
    .arg("projects")
    .status()
    .expect("mkdir command should execute successfully");

if status.success() {
    println!("'projects/' directory created");
} else {
    println!("failed to create 'projects/' directory: {status}");
}
```

## `exit_ok`

```rust
pub fn exit_ok(&self) -> Result<(), ExitStatusError>
```

`impl ExitStatus`. Nightly-only: `exit_status_error`.

Was termination successful?  Returns a `Result`.

### Examples

```rust
#![feature(exit_status_error)]
# if cfg!(all(unix, not(all(target_vendor = "apple", not(target_os = "macos"))))) {
use std::process::Command;

let status = Command::new("ls")
    .arg("/dev/nonexistent")
    .status()
    .expect("ls command should execute successfully");

println!("ls: {status}");
status.exit_ok().expect_err("/dev/nonexistent could be listed!");
# } // cfg!(unix)
```

Source: [`process.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/process.rs#L1986).
