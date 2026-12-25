# `std::marker::PhantomContravariantLifetime` struct

```rust
#[repr(transparent)]
pub struct PhantomContravariantLifetime<'a>(/* private fields */);
```

`std::marker::PhantomContravariantLifetime`, also `core::marker::PhantomContravariantLifetime`. Nightly-only: `phantom_variance_markers`.

Zero-sized type used to mark a lifetime as contravariant.

Contravariant lifetimes must live at most as long as declared. See [the reference](../../../language/type-system/variance.md) for
more information.

Note: If `'a` is otherwise covariant or invariant, the resulting type is invariant.

## Layout

For all `'a`, the following are guaranteed:

* `size_of::<PhantomContravariantLifetime<'a>>() == 0`
* `align_of::<PhantomContravariantLifetime<'a>>() == 1`

## `new`

```rust
pub const fn new() -> Self
```

`impl PhantomContravariantLifetime<'_>`. Nightly-only: `phantom_variance_markers`.

Constructs a new instance of the variance marker.

## Trait implementations

```rust
impl<'a> Default for PhantomContravariantLifetime<'a>
impl<'a> Clone for PhantomContravariantLifetime<'a>
impl<'a> Copy for PhantomContravariantLifetime<'a>
impl<'a> StructuralPartialEq for PhantomContravariantLifetime<'a>
impl<'a> PartialEq for PhantomContravariantLifetime<'a>
impl<'a> Eq for PhantomContravariantLifetime<'a>
impl<'a> PartialOrd for PhantomContravariantLifetime<'a>
impl<'a> Ord for PhantomContravariantLifetime<'a>
impl<'a> Hash for PhantomContravariantLifetime<'a>
impl Variance for PhantomContravariantLifetime<'_>
impl Debug for PhantomContravariantLifetime<'_>
```

Source: [`variance.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/marker/variance.rs#L130).
