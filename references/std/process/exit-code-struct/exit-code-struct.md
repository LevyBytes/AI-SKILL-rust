# `std::process::ExitCode` struct

`std::process::ExitCode`.

```rust
#[must_use]
pub struct ExitCode(/* private fields */);
```

Stable since 1.61.0.

This type represents the status code the current process can return
to its parent under normal termination.

`ExitCode` is intended to be consumed only by the standard library (via
[`Termination::report()`](../termination-trait.md#report)). For forwards compatibility with potentially
unusual targets, this type currently does not provide `Eq`, `Hash`, or
access to the raw value. This type does provide `PartialEq` for
comparison, but note that there may potentially be multiple failure
codes, some of which will _not_ compare equal to `ExitCode::FAILURE`.
The standard library provides the canonical `SUCCESS` and `FAILURE`
exit codes as well as `From<u8> for ExitCode` for constructing other
arbitrary exit codes.

## Portability

Numeric values used in this type don't have portable meanings, and
different platforms may mask different amounts of them.

For the platform's canonical successful and unsuccessful codes, see
the [`SUCCESS`](exit-code-values.md#success) and [`FAILURE`](exit-code-values.md#failure) associated items.

## Differences from `ExitStatus`

`ExitCode` is intended for terminating the currently running process, via
the `Termination` trait, in contrast to [`ExitStatus`](../exit-status-struct/exit-status-struct.md), which represents the
termination of a child process. These APIs are separate due to platform
compatibility differences and their expected usage; it is not generally
possible to exactly reproduce an `ExitStatus` from a child for the current
process after the fact.

## Examples

`ExitCode` can be returned from the `main` function of a crate, as it implements
[`Termination`](../termination-trait.md):

```rust
use std::process::ExitCode;
# fn check_foo() -> bool { true }

fn main() -> ExitCode {
    if !check_foo() {
        return ExitCode::from(42);
    }

    ExitCode::SUCCESS
}
```

## Trait implementations

```rust
impl ExitCodeExt for ExitCode
impl Clone for ExitCode
impl Copy for ExitCode
impl Debug for ExitCode
impl StructuralPartialEq for ExitCode
impl PartialEq for ExitCode
impl Default for ExitCode
impl From<u8> for ExitCode
impl Termination for ExitCode
```

Source: [`process.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/process.rs#L2210).
