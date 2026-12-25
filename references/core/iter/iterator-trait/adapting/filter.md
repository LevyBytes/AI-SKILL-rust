# `Iterator`: `filter`

```rust
fn filter<P>(self, predicate: P) -> Filter<Self, P>
where
    Self: Sized,
    P: FnMut(&Self::Item) -> bool,
```

Provided. Stable since 1.0.0; const is nightly-only: `const_iter`.

Creates an iterator which uses a closure to determine if an element
should be yielded.

Given an element the closure must return `true` or `false`. The returned
iterator will yield only the elements for which the closure returns
`true`.

## Examples

Basic usage:

```rust
let a = [0i32, 1, 2];

let mut iter = a.into_iter().filter(|x| x.is_positive());

assert_eq!(iter.next(), Some(1));
assert_eq!(iter.next(), Some(2));
assert_eq!(iter.next(), None);
```

Because the closure passed to `filter()` takes a reference, and many
iterators iterate over references, this leads to a possibly confusing
situation, where the type of the closure is a double reference:

```rust
let s = &[0, 1, 2];

let mut iter = s.iter().filter(|x| **x > 1); // needs two *s!

assert_eq!(iter.next(), Some(&2));
assert_eq!(iter.next(), None);
```

It's common to instead use destructuring on the argument to strip away one:

```rust
let s = &[0, 1, 2];

let mut iter = s.iter().filter(|&x| *x > 1); // both & and *

assert_eq!(iter.next(), Some(&2));
assert_eq!(iter.next(), None);
```

or both:

```rust
let s = &[0, 1, 2];

let mut iter = s.iter().filter(|&&x| x > 1); // two &s

assert_eq!(iter.next(), Some(&2));
assert_eq!(iter.next(), None);
```

of these layers.

Note that `iter.filter(f).next()` is equivalent to `iter.find(f)`.

Source: [`iterator.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/iter/traits/iterator.rs#L952).
