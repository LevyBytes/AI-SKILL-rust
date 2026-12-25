# `std::slice::Iter` struct: declaration and traits

`std::slice::Iter`, also `core::slice::Iter`.

```rust
#[must_use = "iterators are lazy and do nothing unless consumed"]
pub struct Iter<'a, T: 'a> { /* private fields */ }
```

Stable since 1.0.0.

Immutable slice iterator

This struct is created by the [`iter`](../../primitive-types/slice-type/iterating-with-iter-and-iter-mut.md#iter) method on [slices](../../primitive-types/slice-type/slice-type.md).

## Examples

Basic usage:

```rust
// First, we need a slice to call the `iter` method on:
let slice = &[1, 2, 3];

// Then we call `iter` on the slice to get the `Iter` iterator,
// and iterate over it:
for element in slice.iter() {
    println!("{element}");
}

// This for loop actually already works without calling `iter`:
for element in slice {
    println!("{element}");
}
```

## Trait implementations

```rust
impl<T: Debug> Debug for Iter<'_, T>
impl<T: Sync> Sync for Iter<'_, T>
impl<T: Sync> Send for Iter<'_, T>
impl<T> ExactSizeIterator for Iter<'_, T>
impl<'a, T> Iterator for Iter<'a, T>
impl<'a, T> DoubleEndedIterator for Iter<'a, T>
impl<T> FusedIterator for Iter<'_, T>
impl<T> TrustedLen for Iter<'_, T>
impl<T> Default for Iter<'_, T>
impl<T> Clone for Iter<'_, T>
impl<T> AsRef<[T]> for Iter<'_, T>
```

Source: [`iter.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/slice/iter.rs#L67).
