# `std::process::Output` struct and `exit_ok`

```rust
pub struct Output {
    pub status: ExitStatus,
    pub stdout: Vec<u8>,
    pub stderr: Vec<u8>,
}
```

`std::process::Output`. Stable since 1.0.0.

The output of a finished process.

This is returned in a Result by either the [`output`](command-struct/output.md) method of a
[`Command`](command-struct/command-struct.md), or the [`wait_with_output`](child-struct/wait-with-output.md) method of a [`Child`](child-struct/child-struct.md)
process.

## Fields

- **`status: ExitStatus`**: The status (exit code) of the process.
- **`stdout: Vec<u8>`**: The data that the process wrote to stdout.
- **`stderr: Vec<u8>`**: The data that the process wrote to stderr.

## `exit_ok`

```rust
pub fn exit_ok(self) -> Result<Self, ExitStatusError>
```

`impl Output`. Nightly-only: `exit_status_error`.

Returns an error if a nonzero exit status was received.

If the [`Command`](command-struct/command-struct.md) exited successfully,
`self` is returned.

This is equivalent to calling [`exit_ok`](exit-status-struct/success-and-exit-ok.md#exit_ok)
on `Output.status`.

Note that this will throw away the `Output::stderr` field in the error case.
If the child process outputs useful informantion to stderr, you can:

* Use `cmd.stderr(Stdio::inherit())` to forward the
  stderr child process to the parent's stderr,
  usually printing it to console where the user can see it.
  This is usually correct for command-line applications.
* Capture `stderr` using a custom error type.
  This is usually correct for libraries.

### Examples

```rust
# #![allow(unused_features)]
#![feature(exit_status_error)]
# #[cfg(all(unix, not(target_os = "android"), not(all(target_vendor = "apple", not(target_os = "macos")))))] {
use std::process::Command;
assert!(Command::new("false").output().unwrap().exit_ok().is_err());
# }
```

## Trait implementations

```rust
impl StructuralPartialEq for Output
impl PartialEq for Output
impl Eq for Output
impl Clone for Output
impl Debug for Output
```

Source: [`process.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/process.rs#L1465).
