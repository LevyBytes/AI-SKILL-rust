# `Iterator`: `take`

```rust
fn take(self, n: usize) -> Take<Self>
where
    Self: Sized,
```

Provided. Stable since 1.0.0; const is nightly-only: `const_iter`.

Creates an iterator that yields the first `n` elements, or fewer
if the underlying iterator ends sooner.

`take(n)` yields elements until `n` elements are yielded or the end of
the iterator is reached (whichever happens first).
The returned iterator is a prefix of length `n` if the original iterator
contains at least `n` elements, otherwise it contains all of the
(fewer than `n`) elements of the original iterator.

## Examples

Basic usage:

```rust
let a = [1, 2, 3];

let mut iter = a.into_iter().take(2);

assert_eq!(iter.next(), Some(1));
assert_eq!(iter.next(), Some(2));
assert_eq!(iter.next(), None);
```

`take()` is often used with an infinite iterator, to make it finite:

```rust
let mut iter = (0..).take(3);

assert_eq!(iter.next(), Some(0));
assert_eq!(iter.next(), Some(1));
assert_eq!(iter.next(), Some(2));
assert_eq!(iter.next(), None);
```

If less than `n` elements are available,
`take` will limit itself to the size of the underlying iterator:

```rust
let v = [1, 2];
let mut iter = v.into_iter().take(5);
assert_eq!(iter.next(), Some(1));
assert_eq!(iter.next(), Some(2));
assert_eq!(iter.next(), None);
```

Use [`by_ref`](../advancing/by-ref.md) to take from the iterator without consuming it, and then
continue using the original iterator:

```rust
let mut words = ["hello", "world", "of", "Rust"].into_iter();

// Take the first two words.
let hello_world: Vec<_> = words.by_ref().take(2).collect();
assert_eq!(hello_world, vec!["hello", "world"]);

// Collect the rest of the words.
// We can only do this because we used `by_ref` earlier.
let of_rust: Vec<_> = words.collect();
assert_eq!(of_rust, vec!["of", "Rust"]);
```

Source: [`iterator.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/iter/traits/iterator.rs#L1447).
