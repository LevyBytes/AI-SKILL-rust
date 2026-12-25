# `Iterator`: `by_ref`

```rust
fn by_ref(&mut self) -> &mut Self
where
    Self: Sized,
```

Provided. Stable since 1.0.0; const is nightly-only: `const_iter`.

Creates a "by reference" adapter for this instance of `Iterator`.

Consuming method calls (direct or indirect calls to `next`)
on the "by reference" adapter will consume the original iterator,
but ownership-taking methods (those with a `self` parameter)
only take ownership of the "by reference" iterator.

This is useful for applying ownership-taking methods
(such as `take` in the example below)
without giving up ownership of the original iterator,
so you can use the original iterator afterwards.

Uses [`impl<I: Iterator + ?Sized> Iterator for &mut I { type Item = I::Item; ...}`](../iterator-trait-and-item.md).

## Examples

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

Source: [`iterator.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/iter/traits/iterator.rs#L1950).
