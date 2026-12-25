# `DoubleEndedIterator`: `nth_back`

```rust
fn nth_back(&mut self, n: usize) -> Option<Self::Item>
```

Provided. Stable since 1.37.0.

Returns the `n`th element from the end of the iterator.

This is essentially the reversed version of [`Iterator::nth()`](../iterator-trait/advancing/nth.md).
Although like most indexing operations, the count starts from zero, so
`nth_back(0)` returns the first value from the end, `nth_back(1)` the
second, and so on.

Note that all elements between the end and the returned element will be
consumed, including the returned element. This also means that calling
`nth_back(0)` multiple times on the same iterator will return different
elements.

`nth_back()` will return [`None`](../../option/option-enum/option-enum.md) if `n` is greater than or equal to the
length of the iterator.

## Examples

Basic usage:

```rust
let a = [1, 2, 3];
assert_eq!(a.iter().nth_back(2), Some(&1));
```

Calling `nth_back()` multiple times doesn't rewind the iterator:

```rust
let a = [1, 2, 3];

let mut iter = a.iter();

assert_eq!(iter.nth_back(1), Some(&2));
assert_eq!(iter.nth_back(1), None);
```

Returning `None` if there are less than `n + 1` elements:

```rust
let a = [1, 2, 3];
assert_eq!(a.iter().nth_back(10), None);
```

Source: [`double_ended.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/iter/traits/double_ended.rs#L243).
