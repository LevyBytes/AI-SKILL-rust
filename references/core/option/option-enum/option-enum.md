# `std::option::Option` enum

`std::option::Option`, also `core::option::Option`.

```rust
pub enum Option<T> {
    None,
    Some(T),
}
```

Stable since 1.0.0.

The `Option` type. See [the module level documentation](../option-module.md) for more.

## Variants

- **`None`**: No value.
- **`Some`**: Some value of type `T`.

Source: [`option.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/option.rs#L598).
