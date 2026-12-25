# `std::process::ExitStatusError` struct

`std::process::ExitStatusError`.

```rust
pub struct ExitStatusError(/* private fields */);
```

Nightly-only: `exit_status_error`.

Describes the result of a process after it has failed

Produced by the [`.exit_ok`](../exit-status-struct/success-and-exit-ok.md#exit_ok) method on [`ExitStatus`](../exit-status-struct/exit-status-struct.md).

## Examples

```rust
#![feature(exit_status_error)]
# if cfg!(all(unix, not(target_os = "android"), not(all(target_vendor = "apple", not(target_os = "macos"))))) {
use std::process::{Command, ExitStatusError};

fn run(cmd: &str) -> Result<(), ExitStatusError> {
    Command::new(cmd).status().unwrap().exit_ok()?;
    Ok(())
}

run("true").unwrap();
run("false").unwrap_err();
# } // cfg!(unix)
```

## Trait implementations

```rust
impl ExitStatusExt for ExitStatusError
impl StructuralPartialEq for ExitStatusError
impl PartialEq for ExitStatusError
impl Eq for ExitStatusError
impl Clone for ExitStatusError
impl Copy for ExitStatusError
impl Debug for ExitStatusError
impl From<ExitStatusError> for ExitStatus
impl Display for ExitStatusError
impl Error for ExitStatusError
```

Source: [`process.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/process.rs#L2067).
