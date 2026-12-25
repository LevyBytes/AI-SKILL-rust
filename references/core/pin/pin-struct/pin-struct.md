# `std::pin::Pin` struct, its layout and ABI

## `std::pin::Pin` struct

```rust
#[repr(transparent)]
pub struct Pin<Ptr> { /* private fields */ }
```

`std::pin::Pin`, also `core::pin::Pin`.

Stable since 1.33.0.

A pointer which pins its pointee in place.

`Pin` is a wrapper around some kind of pointer `Ptr` which makes that pointer "pin" its
pointee value in place, thus preventing the value referenced by that pointer from being moved
or otherwise invalidated at that place in memory unless it implements [`Unpin`](../../marker/unpin-trait.md).

*See the [`pin` module](../pin-module.md) documentation for a more thorough exploration of pinning.*

## Layout and ABI

`Pin<Ptr>` is guaranteed to have the same memory layout and ABI[^noalias] as `Ptr`.

[^noalias]: There is a bit of nuance here that is still being decided about whether the
aliasing semantics of `Pin<&mut T>` should be different than `&mut T`, but this is true as of
today.

Source: [`pin.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/pin.rs#L1091).
