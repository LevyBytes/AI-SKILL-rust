# `Iterator`: `map`

```rust
fn map<B, F>(self, f: F) -> Map<Self, F>
where
    Self: Sized,
    F: FnMut(Self::Item) -> B,
```

Provided. Stable since 1.0.0; const is nightly-only: `const_iter`.

Takes a closure and creates an iterator which calls that closure on each
element.

`map()` transforms one iterator into another, by means of its argument:
something that implements [`FnMut`](../../../ops/closure-traits/fn-mut-trait.md). It produces a new iterator which
calls this closure on each element of the original iterator.

If you are good at thinking in types, you can think of `map()` like this:
If you have an iterator that gives you elements of some type `A`, and
you want an iterator of some other type `B`, you can use `map()`,
passing a closure that takes an `A` and returns a `B`.

`map()` is conceptually similar to a [`for`](../../../../book/common-programming-concepts/control-flow/looping-over-a-collection-by-index.md) loop. However, as `map()` is
lazy, it is best used when you're already working with other iterators.
If you're doing some sort of looping for a side effect, it's considered
more idiomatic to use [`for`](../../../../book/common-programming-concepts/control-flow/looping-over-a-collection-by-index.md) than `map()`.

## Examples

Basic usage:

```rust
let a = [1, 2, 3];

let mut iter = a.iter().map(|x| 2 * x);

assert_eq!(iter.next(), Some(2));
assert_eq!(iter.next(), Some(4));
assert_eq!(iter.next(), Some(6));
assert_eq!(iter.next(), None);
```

If you're doing some sort of side effect, prefer [`for`](../../../../book/common-programming-concepts/control-flow/looping-over-a-collection-by-index.md) to `map()`:

```rust
# #![allow(unused_must_use)]
// don't do this:
(0..5).map(|x| println!("{x}"));

// it won't even execute, as it is lazy. Rust will warn you about this.

// Instead, use a for-loop:
for x in 0..5 {
    println!("{x}");
}
```

Source: [`iterator.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/iter/traits/iterator.rs#L831).
