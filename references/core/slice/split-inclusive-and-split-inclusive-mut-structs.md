# `std::slice::SplitInclusive` and `SplitInclusiveMut` structs

## `SplitInclusive` struct

```rust
#[must_use = "iterators are lazy and do nothing unless consumed"]
pub struct SplitInclusive<'a, T: 'a, P>
where
    P: FnMut(&T) -> bool,
{ /* private fields */ }
```

`std::slice::SplitInclusive`, also `core::slice::SplitInclusive`. Stable since 1.51.0.

An iterator over subslices separated by elements that match a predicate
function. Unlike `Split`, it contains the matched part as a terminator
of the subslice.

This struct is created by the [`split_inclusive`](../primitive-types/slice-type/splitting/split-inclusive-and-split-inclusive-mut.md#split_inclusive) method on [slices](../primitive-types/slice-type/slice-type.md).

### Example

```rust
let slice = [10, 40, 33, 20];
let mut iter = slice.split_inclusive(|num| num % 3 == 0);
assert_eq!(iter.next(), Some(&[10, 40, 33][..]));
assert_eq!(iter.next(), Some(&[20][..]));
assert_eq!(iter.next(), None);
```

### Trait implementations

```rust
impl<T: Debug, P> Debug for SplitInclusive<'_, T, P> where P: FnMut(&T) -> bool
impl<T, P> Clone for SplitInclusive<'_, T, P> where P: Clone + FnMut(&T) -> bool
impl<'a, T, P> Iterator for SplitInclusive<'a, T, P> where P: FnMut(&T) -> bool
impl<'a, T, P> DoubleEndedIterator for SplitInclusive<'a, T, P> where P: FnMut(&T) -> bool
impl<T, P> FusedIterator for SplitInclusive<'_, T, P> where P: FnMut(&T) -> bool
```

## `SplitInclusiveMut` struct

```rust
#[must_use = "iterators are lazy and do nothing unless consumed"]
pub struct SplitInclusiveMut<'a, T: 'a, P>
where
    P: FnMut(&T) -> bool,
{ /* private fields */ }
```

`std::slice::SplitInclusiveMut`, also `core::slice::SplitInclusiveMut`. Stable since 1.51.0.

An iterator over the mutable subslices of the vector which are separated
by elements that match `pred`. Unlike `SplitMut`, it contains the matched
parts in the ends of the subslices.

This struct is created by the [`split_inclusive_mut`](../primitive-types/slice-type/splitting/split-inclusive-and-split-inclusive-mut.md#split_inclusive_mut) method on [slices](../primitive-types/slice-type/slice-type.md).

### Example

```rust
let mut v = [10, 40, 30, 20, 60, 50];
let iter = v.split_inclusive_mut(|num| *num % 3 == 0);
```

### Trait implementations

```rust
impl<T: Debug, P> Debug for SplitInclusiveMut<'_, T, P> where P: FnMut(&T) -> bool
impl<'a, T, P> Iterator for SplitInclusiveMut<'a, T, P> where P: FnMut(&T) -> bool
impl<'a, T, P> DoubleEndedIterator for SplitInclusiveMut<'a, T, P> where P: FnMut(&T) -> bool
impl<T, P> FusedIterator for SplitInclusiveMut<'_, T, P> where P: FnMut(&T) -> bool
```

Source: [`iter.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/slice/iter.rs#L555).
