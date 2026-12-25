# `std::result::Result` enum

`std::result::Result`, also `core::result::Result`.

```rust
#[must_use = "this `Result` may be an `Err` variant, which should be handled"]
pub enum Result<T, E> {
    Ok(T),
    Err(E),
}
```

Stable since 1.0.0.

`Result` is a type that represents either success (`Ok`) or failure (`Err`).

See the [module documentation](../result-module.md) for details.

## Variants

- **`Ok`**: Contains the success value
- **`Err`**: Contains the error value

Source: [`result.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/result.rs#L558).
