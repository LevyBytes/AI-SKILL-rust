# `std::slice::SplitN` and `SplitNMut` structs

## `SplitN` struct

```rust
#[must_use = "iterators are lazy and do nothing unless consumed"]
pub struct SplitN<'a, T: 'a, P>
where
    P: FnMut(&T) -> bool,
{ /* private fields */ }
```

`std::slice::SplitN`, also `core::slice::SplitN`. Stable since 1.0.0.

An iterator over subslices separated by elements that match a predicate
function, limited to a given number of splits.

This struct is created by the [`splitn`](../primitive-types/slice-type/splitting/splitn-and-splitn-mut.md#splitn) method on [slices](../primitive-types/slice-type/slice-type.md).

### Example

```rust
let slice = [10, 40, 30, 20, 60, 50];
let mut iter = slice.splitn(2, |num| *num % 3 == 0);
assert_eq!(iter.next(), Some(&[10, 40][..]));
assert_eq!(iter.next(), Some(&[20, 60, 50][..]));
assert_eq!(iter.next(), None);
```

### Trait implementations

```rust
impl<T: Debug, P> Debug for SplitN<'_, T, P> where P: FnMut(&T) -> bool
impl<'a, T, P> Iterator for SplitN<'a, T, P> where P: FnMut(&T) -> bool
impl<'a, T, P> FusedIterator for SplitN<'a, T, P> where P: FnMut(&T) -> bool
```

## `SplitNMut` struct

```rust
#[must_use = "iterators are lazy and do nothing unless consumed"]
pub struct SplitNMut<'a, T: 'a, P>
where
    P: FnMut(&T) -> bool,
{ /* private fields */ }
```

`std::slice::SplitNMut`, also `core::slice::SplitNMut`. Stable since 1.0.0.

An iterator over subslices separated by elements that match a predicate
function, limited to a given number of splits.

This struct is created by the [`splitn_mut`](../primitive-types/slice-type/splitting/splitn-and-splitn-mut.md#splitn_mut) method on [slices](../primitive-types/slice-type/slice-type.md).

### Example

```rust
let mut slice = [10, 40, 30, 20, 60, 50];
let iter = slice.splitn_mut(2, |num| *num % 3 == 0);
```

### Trait implementations

```rust
impl<T: Debug, P> Debug for SplitNMut<'_, T, P> where P: FnMut(&T) -> bool
impl<'a, T, P> Iterator for SplitNMut<'a, T, P> where P: FnMut(&T) -> bool
impl<'a, T, P> FusedIterator for SplitNMut<'a, T, P> where P: FnMut(&T) -> bool
```

Source: [`iter.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/slice/iter.rs#L1155).
