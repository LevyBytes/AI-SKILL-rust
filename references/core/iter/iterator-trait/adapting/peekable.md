# `Iterator`: `peekable`

```rust
fn peekable(self) -> Peekable<Self>
where
    Self: Sized,
```

Provided. Stable since 1.0.0; const is nightly-only: `const_iter`.

Creates an iterator which can use the [`peek`](../../adapter-types/peekable-struct/peek-and-peek-mut.md#peek) and [`peek_mut`](../../adapter-types/peekable-struct/peek-and-peek-mut.md#peek_mut) methods
to look at the next element of the iterator without consuming it. See
their documentation for more information.

Note that the underlying iterator is still advanced when [`peek`](../../adapter-types/peekable-struct/peek-and-peek-mut.md#peek) or
[`peek_mut`](../../adapter-types/peekable-struct/peek-and-peek-mut.md#peek_mut) are called for the first time: In order to retrieve the
next element, [`next`](../advancing/next.md) is called on the underlying iterator, hence any
side effects (i.e. anything other than fetching the next value) of
the [`next`](../advancing/next.md) method will occur.

## Examples

Basic usage:

```rust
let xs = [1, 2, 3];

let mut iter = xs.into_iter().peekable();

// peek() lets us see into the future
assert_eq!(iter.peek(), Some(&1));
assert_eq!(iter.next(), Some(1));

assert_eq!(iter.next(), Some(2));

// we can peek() multiple times, the iterator won't advance
assert_eq!(iter.peek(), Some(&3));
assert_eq!(iter.peek(), Some(&3));

assert_eq!(iter.next(), Some(3));

// after the iterator is finished, so is peek()
assert_eq!(iter.peek(), None);
assert_eq!(iter.next(), None);
```

Using [`peek_mut`](../../adapter-types/peekable-struct/peek-and-peek-mut.md#peek_mut) to mutate the next item without advancing the
iterator:

```rust
let xs = [1, 2, 3];

let mut iter = xs.into_iter().peekable();

// `peek_mut()` lets us see into the future
assert_eq!(iter.peek_mut(), Some(&mut 1));
assert_eq!(iter.peek_mut(), Some(&mut 1));
assert_eq!(iter.next(), Some(1));

if let Some(p) = iter.peek_mut() {
    assert_eq!(*p, 2);
    // put a value into the iterator
    *p = 1000;
}

// The value reappears as the iterator continues
assert_eq!(iter.collect::<Vec<_>>(), vec![1000, 3]);
```

Source: [`iterator.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/iter/traits/iterator.rs#L1115).
