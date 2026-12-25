# `Stdio`: conversions from `io::Stdout` and `io::Stderr`

## `From<Stdout>` for `Stdio`

```rust
impl From<Stdout> for Stdio {
    fn from(inherit: Stdout) -> Stdio;
}
```

Stable since 1.74.0.

Redirect command stdout/stderr to our stdout

### Examples

```rust
#![feature(exit_status_error)]
use std::io;
use std::process::Command;

# fn test() -> Result<(), Box<dyn std::error::Error>> {
let output = Command::new("whoami")
    .stdout(io::stdout())
    .output()?;
output.status.exit_ok()?;
assert!(output.stdout.is_empty());
# Ok(())
# }
#
# if cfg!(all(unix, not(target_os = "android"), not(all(target_vendor = "apple", not(target_os = "macos"))))) {
#     test().unwrap();
# }
```

## `From<Stderr>` for `Stdio`

```rust
impl From<Stderr> for Stdio {
    fn from(inherit: Stderr) -> Stdio;
}
```

Stable since 1.74.0.

Redirect command stdout/stderr to our stderr

### Examples

```rust
#![feature(exit_status_error)]
use std::io;
use std::process::Command;

# fn test() -> Result<(), Box<dyn std::error::Error>> {
let output = Command::new("whoami")
    .stdout(io::stderr())
    .output()?;
output.status.exit_ok()?;
assert!(output.stdout.is_empty());
# Ok(())
# }
#
# if cfg!(all(unix, not(target_os = "android"), not(all(target_vendor = "apple", not(target_os = "macos"))))) {
#     test().unwrap();
# }
```

Source: [`process.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/process.rs#L1826).
