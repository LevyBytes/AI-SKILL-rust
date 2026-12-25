# `ErrorKind` implementations of `Display`

```rust
impl Display for ErrorKind {
    fn fmt(&self, fmt: &mut Formatter<'_>) -> Result;
}
```

Stable since 1.60.0.

Shows a human-readable description of the [`ErrorKind`](error-kind-enum.md).

This is similar to `impl Display for Error`, but doesn't require first converting to Error.

## Examples

```rust
use core::io::ErrorKind;
assert_eq!("entity not found", ErrorKind::NotFound.to_string());
```

Source: [`error.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/io/error.rs#L1128).
