# `Pin<&T>`: `get_ref`

```rust
#[must_use]
pub const fn get_ref(self) -> &'a T
```

`impl<'a, T: ?Sized> Pin<&'a T>`. Stable since 1.33.0; const since 1.84.0.

Gets a shared reference out of a pin.

This is safe because it is not possible to move out of a shared reference.
It may seem like there is an issue here with interior mutability: in fact,
it *is* possible to move a `T` out of a `&RefCell<T>`. However, this is
not a problem as long as there does not also exist a `Pin<&T>` pointing
to the inner `T` inside the `RefCell`, and `RefCell<T>` does not let you get a
`Pin<&T>` pointer to its contents. See the discussion on ["pinning projections"](../../pin/projections-and-structural-pinning.md#projections-and-structural-pinning)
for further details.

Note: `Pin` also implements `Deref` to the target, which can be used
to access the inner value. However, `Deref` only provides a reference
that lives for as long as the borrow of the `Pin`, not the lifetime of
the reference contained in the `Pin`. This method allows turning the `Pin` into a reference
with the same lifetime as the reference it wraps.

Source: [`pin.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/pin.rs#L1572).
