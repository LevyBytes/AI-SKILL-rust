# `std::slice::GetDisjointMutError` enum

```rust
pub enum GetDisjointMutError {
    IndexOutOfBounds,
    OverlappingIndices,
}
```

`std::slice::GetDisjointMutError`, also `core::slice::GetDisjointMutError`. Stable since 1.86.0.

The error type returned by [`get_disjoint_mut`](../primitive-types/slice-type/element-access/get-disjoint-mut.md).

It indicates one of two possible errors:

- An index is out-of-bounds.
- The same index appeared multiple times in the array
  (or different but overlapping indices when ranges are provided).

## Examples

```rust
use std::slice::GetDisjointMutError;

let v = &mut [1, 2, 3];
assert_eq!(v.get_disjoint_mut([0, 999]), Err(GetDisjointMutError::IndexOutOfBounds));
assert_eq!(v.get_disjoint_mut([1, 1]), Err(GetDisjointMutError::OverlappingIndices));
```

## Variants

- **`IndexOutOfBounds`**: An index provided was out-of-bounds for the slice.
- **`OverlappingIndices`**: Two indices provided were overlapping.

## Trait implementations

```rust
impl Error for GetDisjointMutError
impl Debug for GetDisjointMutError
impl Clone for GetDisjointMutError
impl StructuralPartialEq for GetDisjointMutError
impl PartialEq for GetDisjointMutError
impl Eq for GetDisjointMutError
impl Display for GetDisjointMutError
```

Source: [`slice`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/slice/mod.rs#L5742).
