# `std::marker::PhantomInvariantLifetime` struct

```rust
#[repr(transparent)]
pub struct PhantomInvariantLifetime<'a>(/* private fields */);
```

`std::marker::PhantomInvariantLifetime`, also `core::marker::PhantomInvariantLifetime`. Nightly-only: `phantom_variance_markers`.

Zero-sized type used to mark a lifetime as invariant.

Invariant lifetimes must be live for the exact length declared, neither shorter nor longer.
See [the reference](../../../language/type-system/variance.md) for more information.

## Layout

For all `'a`, the following are guaranteed:

* `size_of::<PhantomInvariantLifetime<'a>>() == 0`
* `align_of::<PhantomInvariantLifetime<'a>>() == 1`

## `new`

```rust
pub const fn new() -> Self
```

`impl PhantomInvariantLifetime<'_>`. Nightly-only: `phantom_variance_markers`.

Constructs a new instance of the variance marker.

## Trait implementations

```rust
impl<'a> Default for PhantomInvariantLifetime<'a>
impl<'a> Clone for PhantomInvariantLifetime<'a>
impl<'a> Copy for PhantomInvariantLifetime<'a>
impl<'a> StructuralPartialEq for PhantomInvariantLifetime<'a>
impl<'a> PartialEq for PhantomInvariantLifetime<'a>
impl<'a> Eq for PhantomInvariantLifetime<'a>
impl<'a> PartialOrd for PhantomInvariantLifetime<'a>
impl<'a> Ord for PhantomInvariantLifetime<'a>
impl<'a> Hash for PhantomInvariantLifetime<'a>
impl Variance for PhantomInvariantLifetime<'_>
impl Debug for PhantomInvariantLifetime<'_>
```

Source: [`variance.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/marker/variance.rs#L130).
