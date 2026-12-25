# `clippy::result_large_err` (perf)

Group: `clippy::perf`. Default level: warn. Added in: 1.65.0.

Message: function returning `Result` with large `Err` type

## What it does

Checks for functions that return `Result` with an unusually large
`Err`-variant.

## Why is this bad?

A `Result` is at least as large as the `Err`-variant. While we
expect that variant to be seldom used, the compiler needs to reserve
and move that much memory every single time.
Furthermore, errors are often simply passed up the call-stack, making
use of the `?`-operator and its type-conversion mechanics. If the
`Err`-variant further up the call-stack stores the `Err`-variant in
question (as library code often does), it itself needs to be at least
as large, propagating the problem.

## Known problems

The size determined by Clippy is platform-dependent.

## Examples

```rust,no_run
pub enum ParseError {
    UnparsedBytes([u8; 512]),
    UnexpectedEof,
}

// The `Result` has at least 512 bytes, even in the `Ok`-case
pub fn parse() -> Result<(), ParseError> {
    Ok(())
}
```

should be

```rust,no_run
pub enum ParseError {
    UnparsedBytes(Box<[u8; 512]>),
    UnexpectedEof,
}

// The `Result` is slightly larger than a pointer
pub fn parse() -> Result<(), ParseError> {
    Ok(())
}
```

## Configuration

- [`large-error-ignored`](../../configuration/lint-configuration/size-and-complexity-limits/passed-value-variant-error-and-include-sizes.md#large-error-ignored): A list of paths to types that should be ignored as overly large `Err`-variants in a `Result` returned from a function (default: `[]`)
- [`large-error-threshold`](../../configuration/lint-configuration/size-and-complexity-limits/passed-value-variant-error-and-include-sizes.md#large-error-threshold): The maximum size of the `Err`-variant in a `Result` returned from a function (default: `128`)

Source: [`functions/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/functions/mod.rs#L337).
