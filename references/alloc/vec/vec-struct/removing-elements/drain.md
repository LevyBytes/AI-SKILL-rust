# `Vec`: `drain`

```rust
pub fn drain<R>(&mut self, range: R) -> Drain<'_, T, A>
where
    A: AllocatorNightly,
    R: RangeBounds<usize>,
```

`impl<T, A: Allocator> Vec<T, A>`. Stable since 1.6.0.

Removes the subslice indicated by the given range from the vector,
returning a double-ended iterator over the removed subslice.

If the iterator is dropped before being fully consumed,
it drops the remaining removed elements.

The returned iterator keeps a mutable borrow on the vector to optimize
its implementation.

## Panics

Panics if the range has `start_bound > end_bound`, or, if the range is
bounded on either end and past the length of the vector.

## Leaking

If the returned iterator goes out of scope without being dropped (due to
[`mem::forget`](../../../../core/mem/forget-and-forget-unsized.md), for example), the vector may have lost and leaked
elements arbitrarily, including elements outside the range.

## Examples

```rust
let mut v = vec![1, 2, 3];
let u: Vec<_> = v.drain(1..).collect();
assert_eq!(v, &[1]);
assert_eq!(u, &[2, 3]);

// A full range clears the vector, like `clear()` does
v.drain(..);
assert_eq!(v, &[]);
```

Source: [`vec`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/vec/mod.rs#L2974).
