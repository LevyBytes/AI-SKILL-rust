# `std::backtrace::Backtrace` struct

`std::backtrace::Backtrace`.

```rust
#[must_use]
pub struct Backtrace { /* private fields */ }
```

Stable since 1.65.0.

A captured OS thread stack backtrace.

This type represents a stack backtrace for an OS thread captured at a
previous point in time. In some instances the `Backtrace` type may
internally be empty due to configuration. For more information see
`Backtrace::capture`.

## Trait implementations

```rust
impl Debug for Backtrace
impl Display for Backtrace
```

Source: [`backtrace.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/backtrace.rs#L108).
