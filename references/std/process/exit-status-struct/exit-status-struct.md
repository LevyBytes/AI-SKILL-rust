# `std::process::ExitStatus` struct and its default value

## `std::process::ExitStatus` struct

```rust
pub struct ExitStatus(/* private fields */);
```

`std::process::ExitStatus`.

Stable since 1.0.0.

Describes the result of a process after it has terminated.

This `struct` is used to represent the exit status or other termination of a child process.
Child processes are created via the [`Command`](../command-struct/command-struct.md) struct and their exit
status is exposed through the [`status`](../command-struct/status.md) method, or the [`wait`](../child-struct/wait-and-try-wait.md#wait) method
of a [`Child`](../child-struct/child-struct.md) process.

An `ExitStatus` represents every possible disposition of a process.  On Unix this
is the **wait status**.  It is *not* simply an *exit status* (a value passed to `exit`).

For proper error reporting of failed processes, print the value of `ExitStatus` or
`ExitStatusError` using their implementations of [`Display`](../../../core/fmt/display-trait.md).

### Differences from `ExitCode`

[`ExitCode`](../exit-code-struct/exit-code-struct.md) is intended for terminating the currently running process, via
the `Termination` trait, in contrast to `ExitStatus`, which represents the
termination of a child process. These APIs are separate due to platform
compatibility differences and their expected usage; it is not generally
possible to exactly reproduce an `ExitStatus` from a child for the current
process after the fact.

### Trait implementations

```rust
impl ExitStatusExt for ExitStatus
impl StructuralPartialEq for ExitStatus
impl PartialEq for ExitStatus
impl Eq for ExitStatus
impl Clone for ExitStatus
impl Copy for ExitStatus
impl Debug for ExitStatus
impl Default for ExitStatus
impl Display for ExitStatus
impl From<ExitStatusError> for ExitStatus
```

## `Default` for `ExitStatus`

```rust
impl Default for ExitStatus
```

Stable since 1.73.0.

The default value is one which indicates successful completion.

Source: [`process.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/process.rs#L1930).
