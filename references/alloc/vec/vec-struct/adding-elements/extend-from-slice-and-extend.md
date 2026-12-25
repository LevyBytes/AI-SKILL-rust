# `Vec`: appending many elements with `extend_from_slice` and `Extend`

## `extend_from_slice`

```rust
pub fn extend_from_slice(&mut self, other: &[T])
```

`impl<T: Clone, A: Allocator> Vec<T, A>`. Stable since 1.6.0.

Clones and appends all elements in a slice to the `Vec`.

Iterates over the slice `other`, clones each element, and then appends
it to this `Vec`. The `other` slice is traversed in-order.

Note that this function is the same as [`extend`](../vec-struct.md),
except that it also works with slice elements that are Clone but not Copy.
If Rust gets specialization this function may be deprecated.

### Panics

Panics if the new capacity exceeds `isize::MAX` _bytes_.

### Examples

```rust
let mut vec = vec![1];
vec.extend_from_slice(&[2, 3, 4]);
assert_eq!(vec, [1, 2, 3, 4]);
```

## `Extend<&'a T>` for `Vec<T, A>`

```rust
impl<'a, T: Copy + 'a, A: Allocator> Extend<&'a T> for Vec<T, A>
```

Stable since 1.2.0.

Extend implementation that copies elements out of references before pushing them onto the Vec.

This implementation is specialized for slice iterators, where it uses [`copy_from_slice`](../../../../core/primitive-types/slice-type/filling-and-copying/copy-from-slice.md) to
append the entire slice at once.

Source: [`vec`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/vec/mod.rs#L3562).
