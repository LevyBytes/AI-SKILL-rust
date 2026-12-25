# `Iterator`: `all`

```rust
fn all<F>(&mut self, f: F) -> bool
where
    Self: Sized,
    F: FnMut(Self::Item) -> bool,
```

Provided. Stable since 1.0.0; const is nightly-only: `const_iter`.

Tests if every element of the iterator matches a predicate.

`all()` takes a closure that returns `true` or `false`. It applies
this closure to each element of the iterator, and if they all return
`true`, then so does `all()`. If any of them return `false`, it
returns `false`.

`all()` is short-circuiting; in other words, it will stop processing
as soon as it finds a `false`, given that no matter what else happens,
the result will also be `false`.

An empty iterator returns `true`.

## Examples

Basic usage:

```rust
let a = [1, 2, 3];

assert!(a.into_iter().all(|x| x > 0));

assert!(!a.into_iter().all(|x| x > 2));
```

Stopping at the first `false`:

```rust
let a = [1, 2, 3];

let mut iter = a.into_iter();

assert!(!iter.all(|x| x != 2));

// we can still use `iter`, as there are more elements.
assert_eq!(iter.next(), Some(3));
```

Source: [`iterator.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/iter/traits/iterator.rs#L2826).
