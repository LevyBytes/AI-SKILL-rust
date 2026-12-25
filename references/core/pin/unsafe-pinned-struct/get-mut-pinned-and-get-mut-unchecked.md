# `UnsafePinned`: `get_mut_pinned` and `get_mut_unchecked`

## `get_mut_pinned`

```rust
#[must_use]
pub const fn get_mut_pinned(self: Pin<&mut Self>) -> *mut T
```

`impl<T: ?Sized> UnsafePinned<T>`. Nightly-only: `unsafe_pinned`.

Get read-write access to the contents of a pinned `UnsafePinned`.

## `get_mut_unchecked`

```rust
#[must_use]
pub const fn get_mut_unchecked(&mut self) -> *mut T
```

`impl<T: ?Sized> UnsafePinned<T>`. Nightly-only: `unsafe_pinned`.

Get read-write access to the contents of an `UnsafePinned`.

You should usually be using `get_mut_pinned` instead to explicitly track the fact that this
memory is "pinned" due to there being aliases.

Source: [`unsafe_pinned.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/pin/unsafe_pinned.rs#L73).
