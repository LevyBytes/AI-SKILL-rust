# `Pin<&'static T>`: `static_ref` and `static_mut`

## `static_ref`

```rust
pub const fn static_ref(r: &'static T) -> Pin<&'static T>
```

`impl<T: ?Sized> Pin<&'static T>`. Stable since 1.61.0; const since 1.84.0.

Gets a pinning reference from a `&'static` reference.

This is safe because `T` is borrowed immutably for the `'static` lifetime, which
never ends.

## `static_mut`

```rust
pub const fn static_mut(r: &'static mut T) -> Pin<&'static mut T>
```

`impl<T: ?Sized> Pin<&'static mut T>`. Stable since 1.61.0; const since 1.84.0.

Gets a pinning mutable reference from a static mutable reference.

This is safe because `T` is borrowed for the `'static` lifetime, which
never ends.

Source: [`pin.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/pin.rs#L1664).
