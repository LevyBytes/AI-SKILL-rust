# `Peekable`: consuming on a condition with `next_if` and `next_if_eq`

## `next_if`

```rust
pub fn next_if(&mut self, func: impl FnOnce(&I::Item) -> bool) -> Option<I::Item>
```

`impl<I: Iterator> Peekable<I>`. Stable since 1.51.0.

Consume and return the next value of this iterator if a condition is true.

If `func` returns `true` for the next value of this iterator, consume and return it.
Otherwise, return `None`.

### Examples

Consume a number if it's equal to 0.

```rust
let mut iter = (0..5).peekable();
// The first item of the iterator is 0; consume it.
assert_eq!(iter.next_if(|&x| x == 0), Some(0));
// The next item returned is now 1, so `next_if` will return `None`.
assert_eq!(iter.next_if(|&x| x == 0), None);
// `next_if` retains the next item if the predicate evaluates to `false` for it.
assert_eq!(iter.next(), Some(1));
```

Consume any number less than 10.

```rust
let mut iter = (1..20).peekable();
// Consume all numbers less than 10
while iter.next_if(|&x| x < 10).is_some() {}
// The next value returned will be 10
assert_eq!(iter.next(), Some(10));
```

## `next_if_eq`

```rust
pub fn next_if_eq<T>(&mut self, expected: &T) -> Option<I::Item>
where
    T: ?Sized,
    I::Item: PartialEq<T>,
```

`impl<I: Iterator> Peekable<I>`. Stable since 1.51.0.

Consume and return the next item if it is equal to `expected`.

### Example

Consume a number if it's equal to 0.

```rust
let mut iter = (0..5).peekable();
// The first item of the iterator is 0; consume it.
assert_eq!(iter.next_if_eq(&0), Some(0));
// The next item returned is now 1, so `next_if_eq` will return `None`.
assert_eq!(iter.next_if_eq(&0), None);
// `next_if_eq` retains the next item if it was not equal to `expected`.
assert_eq!(iter.next(), Some(1));
```

Source: [`peekable.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/iter/adapters/peekable.rs#L287).
