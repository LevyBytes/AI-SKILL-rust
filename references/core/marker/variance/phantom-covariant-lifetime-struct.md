# `std::marker::PhantomCovariantLifetime` struct

```rust
#[repr(transparent)]
pub struct PhantomCovariantLifetime<'a>(/* private fields */);
```

`std::marker::PhantomCovariantLifetime`, also `core::marker::PhantomCovariantLifetime`. Nightly-only: `phantom_variance_markers`.

Zero-sized type used to mark a lifetime as covariant.

Covariant lifetimes must live at least as long as declared. See [the reference](../../../language/type-system/variance.md) for more
information.

Note: If `'a` is otherwise contravariant or invariant, the resulting type is invariant.

## Layout

For all `'a`, the following are guaranteed:

* `size_of::<PhantomCovariantLifetime<'a>>() == 0`
* `align_of::<PhantomCovariantLifetime<'a>>() == 1`

## `new`

```rust
pub const fn new() -> Self
```

`impl PhantomCovariantLifetime<'_>`. Nightly-only: `phantom_variance_markers`.

Constructs a new instance of the variance marker.

## Trait implementations

```rust
impl<'a> Default for PhantomCovariantLifetime<'a>
impl<'a> Clone for PhantomCovariantLifetime<'a>
impl<'a> Copy for PhantomCovariantLifetime<'a>
impl<'a> StructuralPartialEq for PhantomCovariantLifetime<'a>
impl<'a> PartialEq for PhantomCovariantLifetime<'a>
impl<'a> Eq for PhantomCovariantLifetime<'a>
impl<'a> PartialOrd for PhantomCovariantLifetime<'a>
impl<'a> Ord for PhantomCovariantLifetime<'a>
impl<'a> Hash for PhantomCovariantLifetime<'a>
impl Variance for PhantomCovariantLifetime<'_>
impl Debug for PhantomCovariantLifetime<'_>
```

Source: [`variance.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/marker/variance.rs#L130).
