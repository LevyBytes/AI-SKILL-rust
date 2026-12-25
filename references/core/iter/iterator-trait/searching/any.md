# `Iterator`: `any`

```rust
fn any<F>(&mut self, f: F) -> bool
where
    Self: Sized,
    F: FnMut(Self::Item) -> bool,
```

Provided. Stable since 1.0.0.

Tests if any element of the iterator matches a predicate.

`any()` takes a closure that returns `true` or `false`. It applies
this closure to each element of the iterator, and if any of them return
`true`, then so does `any()`. If they all return `false`, it
returns `false`.

`any()` is short-circuiting; in other words, it will stop processing
as soon as it finds a `true`, given that no matter what else happens,
the result will also be `true`.

An empty iterator returns `false`.

## Examples

Basic usage:

```rust
let a = [1, 2, 3];

assert!(a.into_iter().any(|x| x > 0));

assert!(!a.into_iter().any(|x| x > 5));
```

Stopping at the first `true`:

```rust
let a = [1, 2, 3];

let mut iter = a.into_iter();

assert!(iter.any(|x| x != 2));

// we can still use `iter`, as there are more elements.
assert_eq!(iter.next(), Some(2));
```

Source: [`iterator.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/iter/traits/iterator.rs#L2883).
