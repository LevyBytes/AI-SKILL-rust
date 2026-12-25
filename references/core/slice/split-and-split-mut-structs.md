# `std::slice::Split` and `SplitMut` structs

## `Split` struct

```rust
#[must_use = "iterators are lazy and do nothing unless consumed"]
pub struct Split<'a, T: 'a, P>
where
    P: FnMut(&T) -> bool,
{ /* private fields */ }
```

`std::slice::Split`, also `core::slice::Split`. Stable since 1.0.0.

An iterator over subslices separated by elements that match a predicate
function.

This struct is created by the [`split`](../primitive-types/slice-type/splitting/split-and-split-mut.md#split) method on [slices](../primitive-types/slice-type/slice-type.md).

### Example

```rust
let slice = [10, 40, 33, 20];
let mut iter = slice.split(|num| num % 3 == 0);
assert_eq!(iter.next(), Some(&[10, 40][..]));
assert_eq!(iter.next(), Some(&[20][..]));
assert_eq!(iter.next(), None);
```

### `as_slice`

```rust
pub fn as_slice(&self) -> &'a [T]
```

`impl<'a, T: 'a, P: FnMut(&T) -> bool> Split<'a, T, P>`. Nightly-only: `split_as_slice`.

Returns a slice which contains items not yet handled by split.

#### Example

```rust
#![feature(split_as_slice)]
let slice = [1,2,3,4,5];
let mut split = slice.split(|v| v % 2 == 0);
assert!(split.next().is_some());
assert_eq!(split.as_slice(), &[3,4,5]);
```

### Trait implementations

```rust
impl<T: Debug, P> Debug for Split<'_, T, P> where P: FnMut(&T) -> bool
impl<T, P> Clone for Split<'_, T, P> where P: Clone + FnMut(&T) -> bool
impl<'a, T, P> Iterator for Split<'a, T, P> where P: FnMut(&T) -> bool
impl<'a, T, P> DoubleEndedIterator for Split<'a, T, P> where P: FnMut(&T) -> bool
impl<T, P> FusedIterator for Split<'_, T, P> where P: FnMut(&T) -> bool
```

## `SplitMut` struct

```rust
#[must_use = "iterators are lazy and do nothing unless consumed"]
pub struct SplitMut<'a, T: 'a, P>
where
    P: FnMut(&T) -> bool,
{ /* private fields */ }
```

`std::slice::SplitMut`, also `core::slice::SplitMut`. Stable since 1.0.0.

An iterator over the mutable subslices of the vector which are separated
by elements that match `pred`.

This struct is created by the [`split_mut`](../primitive-types/slice-type/splitting/split-and-split-mut.md#split_mut) method on [slices](../primitive-types/slice-type/slice-type.md).

### Example

```rust
let mut v = [10, 40, 30, 20, 60, 50];
let iter = v.split_mut(|num| *num % 3 == 0);
```

### Trait implementations

```rust
impl<T: Debug, P> Debug for SplitMut<'_, T, P> where P: FnMut(&T) -> bool
impl<'a, T, P> Iterator for SplitMut<'a, T, P> where P: FnMut(&T) -> bool
impl<'a, T, P> DoubleEndedIterator for SplitMut<'a, T, P> where P: FnMut(&T) -> bool
impl<T, P> FusedIterator for SplitMut<'_, T, P> where P: FnMut(&T) -> bool
```

Source: [`iter.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/slice/iter.rs#L399).
