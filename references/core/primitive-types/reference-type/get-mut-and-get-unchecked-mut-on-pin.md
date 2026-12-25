# `Pin<&mut T>`: `get_mut` and `get_unchecked_mut`

## `get_mut`

```rust
#[must_use = "`self` will be dropped if the result is not used"]
pub const fn get_mut(self) -> &'a mut T
where
    T: Unpin,
```

`impl<'a, T: ?Sized> Pin<&'a mut T>`. Stable since 1.33.0; const since 1.84.0.

Gets a mutable reference to the data inside of this `Pin`.

This requires that the data inside this `Pin` is `Unpin`.

Note: `Pin` also implements `DerefMut` to the data, which can be used
to access the inner value. However, `DerefMut` only provides a reference
that lives for as long as the borrow of the `Pin`, not the lifetime of
the `Pin` itself. This method allows turning the `Pin` into a reference
with the same lifetime as the original `Pin`.

## `get_unchecked_mut`

```rust
#[must_use = "`self` will be dropped if the result is not used"]
pub const unsafe fn get_unchecked_mut(self) -> &'a mut T
```

`impl<'a, T: ?Sized> Pin<&'a mut T>`. Stable since 1.33.0; const since 1.84.0.

Gets a mutable reference to the data inside of this `Pin`.

### Safety

This function is unsafe. You must guarantee that you will never move
the data out of the mutable reference you receive when you call this
function, so that the invariants on the `Pin` type can be upheld.

If the underlying data is `Unpin`, `Pin::get_mut` should be used
instead.

Source: [`pin.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/pin.rs#L1600).
