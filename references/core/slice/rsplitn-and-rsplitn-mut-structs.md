# `std::slice::RSplitN` and `RSplitNMut` structs

## `RSplitN` struct

```rust
#[must_use = "iterators are lazy and do nothing unless consumed"]
pub struct RSplitN<'a, T: 'a, P>
where
    P: FnMut(&T) -> bool,
{ /* private fields */ }
```

`std::slice::RSplitN`, also `core::slice::RSplitN`. Stable since 1.0.0.

An iterator over subslices separated by elements that match a
predicate function, limited to a given number of splits, starting
from the end of the slice.

This struct is created by the [`rsplitn`](../primitive-types/slice-type/splitting/rsplitn-and-rsplitn-mut.md#rsplitn) method on [slices](../primitive-types/slice-type/slice-type.md).

### Example

```rust
let slice = [10, 40, 30, 20, 60, 50];
let mut iter = slice.rsplitn(2, |num| *num % 3 == 0);
assert_eq!(iter.next(), Some(&[50][..]));
assert_eq!(iter.next(), Some(&[10, 40, 30, 20][..]));
assert_eq!(iter.next(), None);
```

### Trait implementations

```rust
impl<T: Debug, P> Debug for RSplitN<'_, T, P> where P: FnMut(&T) -> bool
impl<'a, T, P> Iterator for RSplitN<'a, T, P> where P: FnMut(&T) -> bool
impl<'a, T, P> FusedIterator for RSplitN<'a, T, P> where P: FnMut(&T) -> bool
```

## `RSplitNMut` struct

```rust
#[must_use = "iterators are lazy and do nothing unless consumed"]
pub struct RSplitNMut<'a, T: 'a, P>
where
    P: FnMut(&T) -> bool,
{ /* private fields */ }
```

`std::slice::RSplitNMut`, also `core::slice::RSplitNMut`. Stable since 1.0.0.

An iterator over subslices separated by elements that match a
predicate function, limited to a given number of splits, starting
from the end of the slice.

This struct is created by the [`rsplitn_mut`](../primitive-types/slice-type/splitting/rsplitn-and-rsplitn-mut.md#rsplitn_mut) method on [slices](../primitive-types/slice-type/slice-type.md).

### Example

```rust
let mut slice = [10, 40, 30, 20, 60, 50];
let iter = slice.rsplitn_mut(2, |num| *num % 3 == 0);
```

### Trait implementations

```rust
impl<T: Debug, P> Debug for RSplitNMut<'_, T, P> where P: FnMut(&T) -> bool
impl<'a, T, P> Iterator for RSplitNMut<'a, T, P> where P: FnMut(&T) -> bool
impl<'a, T, P> FusedIterator for RSplitNMut<'a, T, P> where P: FnMut(&T) -> bool
```

Source: [`iter.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/slice/iter.rs#L1199).
