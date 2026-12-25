# `NonZero`: viewing `&mut T` as `&mut NonZero<T>` with `from_mut` and `from_mut_unchecked`

## `from_mut`

```rust
#[must_use]
pub fn from_mut(n: &mut T) -> Option<&mut Self>
```

`impl<T> NonZero<T> where T: ZeroablePrimitive`. Nightly-only: `nonzero_from_mut`.

Converts a reference to a non-zero mutable reference
if the referenced value is not zero.

## `from_mut_unchecked`

```rust
#[must_use]
pub unsafe fn from_mut_unchecked(n: &mut T) -> &mut Self
```

`impl<T> NonZero<T> where T: ZeroablePrimitive`. Nightly-only: `nonzero_from_mut`.

Converts a mutable reference to a non-zero mutable reference
without checking whether the referenced value is non-zero.
This results in undefined behavior if the referenced value is zero.

### Safety

The referenced value must not be zero.

Source: [`nonzero.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/nonzero.rs#L427).
