# `Option`: `as_pin_ref` and `as_pin_mut`

## `as_pin_ref`

```rust
#[must_use]
pub const fn as_pin_ref(self: Pin<&Self>) -> Option<Pin<&T>>
```

`impl<T> Option<T>`. Stable since 1.33.0; const since 1.84.0.

Converts from [`Pin<&Option<T>>`](../../pin/pin-struct/pin-struct.md) to [`Option<Pin<&T>>`](../../pin/pin-struct/pin-struct.md).

## `as_pin_mut`

```rust
#[must_use]
pub const fn as_pin_mut(self: Pin<&mut Self>) -> Option<Pin<&mut T>>
```

`impl<T> Option<T>`. Stable since 1.33.0; const since 1.84.0.

Converts from [`Pin<&mut Option<T>>`](../../pin/pin-struct/pin-struct.md) to [`Option<Pin<&mut T>>`](../../pin/pin-struct/pin-struct.md).

Source: [`option.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/option.rs#L780).
