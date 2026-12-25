# `std::cmp::Reverse` struct

```rust
#[repr(transparent)]
pub struct Reverse<T>(pub T);
```

`std::cmp::Reverse`, also `core::cmp::Reverse`. Stable since 1.19.0.

A helper struct for reverse ordering.

This struct is a helper to be used with functions like [`Vec::sort_by_key`](../../alloc/slice/sort-by-key.md) and
can be used to reverse order a part of a key.

## Examples

```rust
use std::cmp::Reverse;

let mut v = vec![1, 2, 3, 4, 5, 6];
v.sort_by_key(|&num| (num > 3, Reverse(num)));
assert_eq!(v, vec![3, 2, 1, 6, 5, 4]);
```

## Trait implementations

```rust
impl<T: PartialEq> StructuralPartialEq for Reverse<T>
impl<T: PartialEq> PartialEq for Reverse<T>
impl<T: Eq> Eq for Reverse<T>
impl<T: Default> Default for Reverse<T>
impl<T: Copy> Copy for Reverse<T>
impl<T: Debug> Debug for Reverse<T>
impl<T: Hash> Hash for Reverse<T>
impl<T: PartialOrd> PartialOrd for Reverse<T>
impl<T: Ord> Ord for Reverse<T>
impl<T: Clone> Clone for Reverse<T>
```

Source: [`cmp.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/cmp.rs#L699).
