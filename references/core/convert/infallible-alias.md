# `std::convert::Infallible` type alias

```rust
pub type Infallible = !;
```

`std::convert::Infallible`, also `core::convert::Infallible`. Stable since 1.34.0.

The error type for errors that can never happen.

Since this is an alias to the never type, a value of this type can never actually exist.
This can be useful for generic APIs that use [`Result`](../result/result-enum/result-enum.md) and parameterize the error type,
to indicate that the result is always [`Ok`](../result/result-enum/result-enum.md).

For example, the [`TryFrom`](try-from-trait.md) trait (conversion that returns a [`Result`](../result/result-enum/result-enum.md))
has a blanket implementation for all types where a reverse [`Into`](into-trait.md#into) implementation exists.

```rust,ignore
impl<T, U> TryFrom<U> for T where U: Into<T> {
    type Error = Infallible;

    fn try_from(value: U) -> Result<Self, Infallible> {
        Ok(U::into(value))  // Never returns `Err`
    }
}
```

Note: Since [`!`](../primitive-types/never-type/never-type.md) (the "never" type) was stabilized in Rust 1.100.0, it is
preferred to use `!` directly unless targeting older Rust versions. `Infallible` may be
deprecated in a future Rust version.

Source: [`convert`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/convert/mod.rs#L915).
