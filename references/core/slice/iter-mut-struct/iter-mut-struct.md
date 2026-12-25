# `std::slice::IterMut` struct: declaration and traits

`std::slice::IterMut`, also `core::slice::IterMut`.

```rust
#[must_use = "iterators are lazy and do nothing unless consumed"]
pub struct IterMut<'a, T: 'a> { /* private fields */ }
```

Stable since 1.0.0.

Mutable slice iterator.

This struct is created by the [`iter_mut`](../../primitive-types/slice-type/iterating-with-iter-and-iter-mut.md#iter_mut) method on [slices](../../primitive-types/slice-type/slice-type.md).

## Examples

Basic usage:

```rust
// First, we need a slice to call the `iter_mut` method on:
let slice = &mut [1, 2, 3];

// Then we call `iter_mut` on the slice to get the `IterMut` iterator,
// iterate over it and increment each element value:
for element in slice.iter_mut() {
    *element += 1;
}

// We now have "[2, 3, 4]":
println!("{slice:?}");
```

## Trait implementations

```rust
impl<T: Debug> Debug for IterMut<'_, T>
impl<T: Sync> Sync for IterMut<'_, T>
impl<T: Send> Send for IterMut<'_, T>
impl<T> AsRef<[T]> for IterMut<'_, T>
impl<T> ExactSizeIterator for IterMut<'_, T>
impl<'a, T> Iterator for IterMut<'a, T>
impl<'a, T> DoubleEndedIterator for IterMut<'a, T>
impl<T> FusedIterator for IterMut<'_, T>
impl<T> TrustedLen for IterMut<'_, T>
impl<T> Default for IterMut<'_, T>
```

Source: [`iter.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/slice/iter.rs#L192).
