# `std::env::VarError` enum

```rust
pub enum VarError {
    NotPresent,
    NotUnicode(OsString),
}
```

`std::env::VarError`. Stable since 1.0.0.

The error type for operations interacting with environment variables.
Possibly returned from [`env::var()`](var-and-var-os.md#var).

## Variants

- **`NotPresent`**: The specified environment variable was not present in the current
  process's environment.
- **`NotUnicode`**: The specified environment variable was found, but it did not contain
  valid unicode data. The found data is returned as a payload of this
  variant.

## Trait implementations

```rust
impl Debug for VarError
impl StructuralPartialEq for VarError
impl PartialEq for VarError
impl Eq for VarError
impl Clone for VarError
impl Display for VarError
impl Error for VarError
```

Source: [`env.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/env.rs#L274).
