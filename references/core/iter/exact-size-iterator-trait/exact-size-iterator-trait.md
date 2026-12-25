# `std::iter::ExactSizeIterator` trait

`std::iter::ExactSizeIterator`, also `core::iter::ExactSizeIterator`.

```rust
pub trait ExactSizeIterator: Iterator
```

Stable since 1.0.0.

An iterator that knows its exact length.

Many [`Iterator`](../iterator-trait/iterator-trait-and-item.md)s don't know how many times they will iterate, but some do.
If an iterator knows how many times it can iterate, providing access to
that information can be useful. For example, if you want to iterate
backwards, a good start is to know where the end is.

When implementing an `ExactSizeIterator`, you must also implement
[`Iterator`](../iterator-trait/iterator-trait-and-item.md). When doing so, the implementation of [`Iterator::size_hint`](../iterator-trait/advancing/size-hint.md)
*must* return the exact size of the iterator.

The [`len`](len.md) method has a default implementation, so you usually shouldn't
implement it. However, you may be able to provide a more performant
implementation than the default, so overriding it in this case makes sense.

Note that this trait is a safe trait and as such does *not* and *cannot*
guarantee that the returned length is correct. This means that `unsafe`
code **must not** rely on the correctness of [`Iterator::size_hint`](../iterator-trait/advancing/size-hint.md). The
unstable and unsafe [`TrustedLen`](../trusted-len-trait.md) trait gives
this additional guarantee.

## When *shouldn't* an adapter be `ExactSizeIterator`?

If an adapter makes an iterator *longer*, then it's usually incorrect for
that adapter to implement `ExactSizeIterator`.  The inner exact-sized
iterator might already be `usize::MAX`-long, and thus the length of the
longer adapted iterator would no longer be exactly representable in `usize`.

This is why [`Chain<A, B>`](../adapter-types/chain-struct.md) isn't `ExactSizeIterator`,
even when `A` and `B` are both `ExactSizeIterator`.

## Examples

Basic usage:

```rust
// a finite range knows exactly how many times it will iterate
let five = 0..5;

assert_eq!(5, five.len());
```

In the [module-level docs](../iter-module-and-organization.md), we implemented an [`Iterator`](../iterator-trait/iterator-trait-and-item.md), `Counter`.
Let's implement `ExactSizeIterator` for it as well:

```rust
# struct Counter {
#     count: usize,
# }
# impl Counter {
#     fn new() -> Counter {
#         Counter { count: 0 }
#     }
# }
# impl Iterator for Counter {
#     type Item = usize;
#     fn next(&mut self) -> Option<Self::Item> {
#         self.count += 1;
#         if self.count < 6 {
#             Some(self.count)
#         } else {
#             None
#         }
#     }
# }
impl ExactSizeIterator for Counter {
    // We can easily calculate the remaining number of iterations.
    fn len(&self) -> usize {
        5 - self.count
    }
}

// And now we can use it!

let mut counter = Counter::new();

assert_eq!(5, counter.len());
let _ = counter.next();
assert_eq!(4, counter.len());
```

Source: [`exact_size.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/iter/traits/exact_size.rs#L86).
