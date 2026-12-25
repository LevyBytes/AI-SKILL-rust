# `slice`: iterating with `for`, `iter` and `iter_mut`

## Iteration

The slices implement `IntoIterator`. The iterator yields references to the
slice elements.

```rust
let numbers: &[i32] = &[0, 1, 2];
for n in numbers {
    println!("{n} is a number!");
}
```

The mutable slice yields mutable references to the elements:

```rust
let mut scores: &mut [i32] = &mut [7, 8, 9];
for score in scores {
    *score += 1;
}
```

This iterator yields mutable references to the slice's elements, so while
the element type of the slice is `i32`, the element type of the iterator is
`&mut i32`.

* [`.iter`](#iter) and [`.iter_mut`](#iter_mut) are the explicit methods to return the default
  iterators.
* Further methods that return iterators are [`.split`](splitting/split-and-split-mut.md#split), [`.splitn`](splitting/splitn-and-splitn-mut.md#splitn),
  [`.chunks`](chunks-and-windows/chunks-and-chunks-mut.md#chunks), [`.windows`](chunks-and-windows/windows-and-array-windows.md#windows) and more.

## `iter`

```rust
pub fn iter(&self) -> Iter<'_, T>
```

`impl<T> [T]`. Stable since 1.0.0; const is nightly-only: `const_slice_make_iter`.

Returns an iterator over the slice.

The iterator yields all items from start to end.

### Examples

```rust
let x = &[1, 2, 4];
let mut iterator = x.iter();

assert_eq!(iterator.next(), Some(&1));
assert_eq!(iterator.next(), Some(&2));
assert_eq!(iterator.next(), Some(&4));
assert_eq!(iterator.next(), None);
```

## `iter_mut`

```rust
pub fn iter_mut(&mut self) -> IterMut<'_, T>
```

`impl<T> [T]`. Stable since 1.0.0; const is nightly-only: `const_slice_make_iter`.

Returns an iterator that allows modifying each value.

The iterator yields all items from start to end.

### Examples

```rust
let x = &mut [1, 2, 4];
for elem in x.iter_mut() {
    *elem += 2;
}
assert_eq!(x, &[3, 4, 6]);
```

Source: [`primitive_docs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/primitive_docs.rs#L916), [`slice`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/slice/mod.rs).
