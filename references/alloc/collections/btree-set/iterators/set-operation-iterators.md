# `btree_set`: the iterators `Difference`, `SymmetricDifference`, `Intersection` and `Union`

## `Difference` struct

```rust
#[must_use = "this returns the difference as an iterator, without modifying either input set"]
pub struct Difference<'a, T: 'a, A: AllocatorClone = Global> { /* private fields */ }
```

`std::collections::btree_set::Difference`, also `alloc::collections::btree_set::Difference`. Stable since 1.0.0.

A lazy iterator producing elements in the difference of `BTreeSet`s.

This `struct` is created by the [`difference`](../btree-set-struct/difference-and-sub-operator.md#difference) method on [`BTreeSet`](../btree-set-struct/btree-set-struct.md).
See its documentation for more.

### Trait implementations

```rust
impl<T: Debug, A: AllocatorClone> Debug for Difference<'_, T, A>
impl<T, A: AllocatorClone> Clone for Difference<'_, T, A>
impl<'a, T: Ord, A: AllocatorClone> Iterator for Difference<'a, T, A>
impl<T: Ord, A: AllocatorClone> FusedIterator for Difference<'_, T, A>
```

## `SymmetricDifference` struct

```rust
#[must_use = "this returns the difference as an iterator, without modifying either input set"]
pub struct SymmetricDifference<'a, T: 'a>(/* private fields */);
```

`std::collections::btree_set::SymmetricDifference`, also `alloc::collections::btree_set::SymmetricDifference`. Stable since 1.0.0.

A lazy iterator producing elements in the symmetric difference of `BTreeSet`s.

This `struct` is created by the [`symmetric_difference`](../btree-set-struct/symmetric-difference-and-bit-xor-operator.md#symmetric_difference) method on
[`BTreeSet`](../btree-set-struct/btree-set-struct.md). See its documentation for more.

### Trait implementations

```rust
impl<T: Debug> Debug for SymmetricDifference<'_, T>
impl<T> Clone for SymmetricDifference<'_, T>
impl<'a, T: Ord> Iterator for SymmetricDifference<'a, T>
impl<T: Ord> FusedIterator for SymmetricDifference<'_, T>
```

## `Intersection` struct

```rust
#[must_use = "this returns the intersection as an iterator, without modifying either input set"]
pub struct Intersection<'a, T: 'a, A: AllocatorClone = Global> { /* private fields */ }
```

`std::collections::btree_set::Intersection`, also `alloc::collections::btree_set::Intersection`. Stable since 1.0.0.

A lazy iterator producing elements in the intersection of `BTreeSet`s.

This `struct` is created by the [`intersection`](../btree-set-struct/intersection-and-bit-and-operator.md#intersection) method on [`BTreeSet`](../btree-set-struct/btree-set-struct.md).
See its documentation for more.

### Trait implementations

```rust
impl<T: Debug, A: AllocatorClone> Debug for Intersection<'_, T, A>
impl<T, A: AllocatorClone> Clone for Intersection<'_, T, A>
impl<'a, T: Ord, A: AllocatorClone> Iterator for Intersection<'a, T, A>
impl<T: Ord, A: AllocatorClone> FusedIterator for Intersection<'_, T, A>
```

## `Union` struct

```rust
#[must_use = "this returns the union as an iterator, without modifying either input set"]
pub struct Union<'a, T: 'a>(/* private fields */);
```

`std::collections::btree_set::Union`, also `alloc::collections::btree_set::Union`. Stable since 1.0.0.

A lazy iterator producing elements in the union of `BTreeSet`s.

This `struct` is created by the [`union`](../btree-set-struct/union-and-bit-or-operator.md#union) method on [`BTreeSet`](../btree-set-struct/btree-set-struct.md).
See its documentation for more.

### Trait implementations

```rust
impl<T: Debug> Debug for Union<'_, T>
impl<T> Clone for Union<'_, T>
impl<'a, T: Ord> Iterator for Union<'a, T>
impl<T: Ord> FusedIterator for Union<'_, T>
```

Source: [`set.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/btree/set.rs#L183).
