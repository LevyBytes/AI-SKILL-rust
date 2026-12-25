# `Peekable`: looking ahead with `peek` and `peek_mut`

## `peek`

```rust
pub fn peek(&mut self) -> Option<&I::Item>
```

`impl<I: Iterator> Peekable<I>`. Stable since 1.0.0.

Returns a reference to the next() value without advancing the iterator.

Like [`next`](../../iterator-trait/advancing/next.md), if there is a value, it is wrapped in a `Some(T)`.
But if the iteration is over, `None` is returned.

Because `peek()` returns a reference, and many iterators iterate over
references, there can be a possibly confusing situation where the
return value is a double reference. You can see this effect in the
examples below.

### Examples

Basic usage:

```rust
let xs = [1, 2, 3];

let mut iter = xs.iter().peekable();

// peek() lets us see into the future
assert_eq!(iter.peek(), Some(&&1));
assert_eq!(iter.next(), Some(&1));

assert_eq!(iter.next(), Some(&2));

// The iterator does not advance even if we `peek` multiple times
assert_eq!(iter.peek(), Some(&&3));
assert_eq!(iter.peek(), Some(&&3));

assert_eq!(iter.next(), Some(&3));

// After the iterator is finished, so is `peek()`
assert_eq!(iter.peek(), None);
assert_eq!(iter.next(), None);
```

## `peek_mut`

```rust
pub fn peek_mut(&mut self) -> Option<&mut I::Item>
```

`impl<I: Iterator> Peekable<I>`. Stable since 1.53.0.

Returns a mutable reference to the next() value without advancing the iterator.

Like [`next`](../../iterator-trait/advancing/next.md), if there is a value, it is wrapped in a `Some(T)`.
But if the iteration is over, `None` is returned.

Because `peek_mut()` returns a reference, and many iterators iterate over
references, there can be a possibly confusing situation where the
return value is a double reference. You can see this effect in the examples
below.

### Examples

Basic usage:

```rust
let mut iter = [1, 2, 3].iter().peekable();

// Like with `peek()`, we can see into the future without advancing the iterator.
assert_eq!(iter.peek_mut(), Some(&mut &1));
assert_eq!(iter.peek_mut(), Some(&mut &1));
assert_eq!(iter.next(), Some(&1));

// Peek into the iterator and set the value behind the mutable reference.
if let Some(p) = iter.peek_mut() {
    assert_eq!(*p, &2);
    *p = &5;
}

// The value we put in reappears as the iterator continues.
assert_eq!(iter.collect::<Vec<_>>(), vec![&5, &3]);
```

Source: [`peekable.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/iter/adapters/peekable.rs#L216).
