# `std::slice::RSplit` and `RSplitMut` structs

## `RSplit` struct

```rust
#[must_use = "iterators are lazy and do nothing unless consumed"]
pub struct RSplit<'a, T: 'a, P>
where
    P: FnMut(&T) -> bool,
{ /* private fields */ }
```

`std::slice::RSplit`, also `core::slice::RSplit`. Stable since 1.27.0.

An iterator over subslices separated by elements that match a predicate
function, starting from the end of the slice.

This struct is created by the [`rsplit`](../primitive-types/slice-type/splitting/rsplit-and-rsplit-mut.md#rsplit) method on [slices](../primitive-types/slice-type/slice-type.md).

### Example

```rust
let slice = [11, 22, 33, 0, 44, 55];
let mut iter = slice.rsplit(|num| *num == 0);
assert_eq!(iter.next(), Some(&[44, 55][..]));
assert_eq!(iter.next(), Some(&[11, 22, 33][..]));
assert_eq!(iter.next(), None);
```

### Trait implementations

```rust
impl<T: Debug, P> Debug for RSplit<'_, T, P> where P: FnMut(&T) -> bool
impl<T, P> Clone for RSplit<'_, T, P> where P: Clone + FnMut(&T) -> bool
impl<'a, T, P> Iterator for RSplit<'a, T, P> where P: FnMut(&T) -> bool
impl<'a, T, P> DoubleEndedIterator for RSplit<'a, T, P> where P: FnMut(&T) -> bool
impl<T, P> FusedIterator for RSplit<'_, T, P> where P: FnMut(&T) -> bool
```

## `RSplitMut` struct

```rust
#[must_use = "iterators are lazy and do nothing unless consumed"]
pub struct RSplitMut<'a, T: 'a, P>
where
    P: FnMut(&T) -> bool,
{ /* private fields */ }
```

`std::slice::RSplitMut`, also `core::slice::RSplitMut`. Stable since 1.27.0.

An iterator over the subslices of the vector which are separated
by elements that match `pred`, starting from the end of the slice.

This struct is created by the [`rsplit_mut`](../primitive-types/slice-type/splitting/rsplit-and-rsplit-mut.md#rsplit_mut) method on [slices](../primitive-types/slice-type/slice-type.md).

### Example

```rust
let mut slice = [11, 22, 33, 0, 44, 55];
let iter = slice.rsplit_mut(|num| *num == 0);
```

### Trait implementations

```rust
impl<T: Debug, P> Debug for RSplitMut<'_, T, P> where P: FnMut(&T) -> bool
impl<'a, T, P> Iterator for RSplitMut<'a, T, P> where P: FnMut(&T) -> bool
impl<'a, T, P> DoubleEndedIterator for RSplitMut<'a, T, P> where P: FnMut(&T) -> bool
impl<T, P> FusedIterator for RSplitMut<'_, T, P> where P: FnMut(&T) -> bool
```

Source: [`iter.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/slice/iter.rs#L932).
