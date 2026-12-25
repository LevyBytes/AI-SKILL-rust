# `DoubleEndedIterator`: `try_rfold`

```rust
fn try_rfold<B, F, R>(&mut self, init: B, f: F) -> R
where
    Self: Sized,
    F: FnMut(B, Self::Item) -> R,
    R: Try<Output = B>,
```

Provided. Stable since 1.27.0; const is nightly-only: `const_iter`.

This is the reverse version of [`Iterator::try_fold()`](../iterator-trait/folding/try-fold.md): it takes
elements starting from the back of the iterator.

## Examples

Basic usage:

```rust
let a = ["1", "2", "3"];
let sum = a.iter()
    .map(|&s| s.parse::<i32>())
    .try_rfold(0, |acc, x| x.and_then(|y| Ok(acc + y)));
assert_eq!(sum, Ok(6));
```

Short-circuiting:

```rust
let a = ["1", "rust", "3"];
let mut it = a.iter();
let sum = it
    .by_ref()
    .map(|&s| s.parse::<i32>())
    .try_rfold(0, |acc, x| x.and_then(|y| Ok(acc + y)));
assert!(sum.is_err());

// Because it short-circuited, the remaining elements are still
// available through the iterator.
assert_eq!(it.next_back(), Some(&"1"));
```

Source: [`double_ended.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/iter/traits/double_ended.rs#L282).
