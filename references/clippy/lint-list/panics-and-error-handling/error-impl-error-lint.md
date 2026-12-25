# `clippy::error_impl_error` (restriction)

Group: `clippy::restriction`. Default level: allow. Added in: 1.73.0.

Message: exported types named `Error` that implement `Error`

## What it does

Checks for types named `Error` that implement `Error`.

## Why restrict this?

It can become confusing when a codebase has 20 types all named `Error`, requiring either
aliasing them in the `use` statement or qualifying them like `my_module::Error`. This
hinders comprehension, as it requires you to memorize every variation of importing `Error`
used across a codebase.

## Example

```rust,ignore
#[derive(Debug)]
pub enum Error { ... }

impl std::fmt::Display for Error { ... }

impl std::error::Error for Error { ... }
```

Source: [`error_impl_error.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/error_impl_error.rs#L10).
