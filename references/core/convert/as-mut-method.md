# `AsMut`: the `as_mut` method

```rust
fn as_mut(&mut self) -> &mut T
```

Required. Stable since 1.0.0; const is nightly-only: `const_convert`.

Converts this type into a mutable reference of the (usually inferred) input type.

Source: [`convert`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/convert/mod.rs#L375).
