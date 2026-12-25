# `Pin<&mut T>`: `into_ref`

```rust
#[must_use = "`self` will be dropped if the result is not used"]
pub const fn into_ref(self) -> Pin<&'a T>
```

`impl<'a, T: ?Sized> Pin<&'a mut T>`. Stable since 1.33.0; const since 1.84.0.

Converts this `Pin<&mut T>` into a `Pin<&T>` with the same lifetime.

Source: [`pin.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/pin.rs#L1583).
