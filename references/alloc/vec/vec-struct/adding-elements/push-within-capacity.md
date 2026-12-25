# `Vec`: `push_within_capacity`

```rust
pub fn push_within_capacity(&mut self, value: T) -> Result<&mut T, T>
```

`impl<T, A: Allocator> Vec<T, A>`. Nightly-only: `vec_push_within_capacity`.

Appends an element and returns a reference to it if there is sufficient spare capacity,
otherwise an error is returned with the element.

Unlike [`push`](push-and-push-mut.md#push) this method will not reallocate when there's insufficient capacity.
The caller should use [`reserve`](../capacity/reserve-and-reserve-exact.md#reserve) or [`try_reserve`](../capacity/try-reserve-and-try-reserve-exact.md#try_reserve) to ensure that there is enough capacity.

## Examples

A manual, panic-free alternative to [`FromIterator`](../../../../core/iter/from-iterator-trait.md):

```rust
#![feature(vec_push_within_capacity)]

use std::collections::TryReserveError;
fn from_iter_fallible<T>(iter: impl Iterator<Item=T>) -> Result<Vec<T>, TryReserveError> {
    let mut vec = Vec::new();
    for value in iter {
        if let Err(value) = vec.push_within_capacity(value) {
            vec.try_reserve(1)?;
            // this cannot fail, the previous line either returned or added at least 1 free slot
            let _ = vec.push_within_capacity(value);
        }
    }
    Ok(vec)
}
assert_eq!(from_iter_fallible(0..100), Ok(Vec::from_iter(0..100)));
```

## Time complexity

Takes *O*(1) time.

Source: [`vec`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/vec/mod.rs#L2779).
