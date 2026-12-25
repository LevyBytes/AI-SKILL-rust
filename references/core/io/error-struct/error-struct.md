# `std::io::Error` struct

`std::io::Error`, also `core::io::Error`.

```rust
pub struct Error { /* private fields */ }
```

Stable since 1.0.0.

The error type for I/O operations of the [`Read`](../../../alloc/io/read-trait/read-trait.md), [`Write`](../write-trait/write-trait.md), [`Seek`](../seek-trait/seek-trait.md), and
associated traits.

Errors mostly originate from the underlying OS, but custom instances of
`Error` can be created with crafted error messages and a particular value of
[`ErrorKind`](../error-kind-enum/error-kind-enum.md).

## Trait implementations

```rust
impl Debug for Error
impl From<ErrorKind> for Error
impl Display for Error
impl Error for Error
```

Source: [`error.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/io/error.rs#L87).
