# `Iterator`: `intersperse`

```rust
fn intersperse(self, separator: Self::Item) -> Intersperse<Self>
where
    Self: Sized,
    Self::Item: Clone,
```

Provided. Nightly-only: `iter_intersperse`; const is nightly-only: `const_iter`.

Creates a new iterator which places a copy of `separator` between items
of the original iterator.

Specifically on fused iterators, it is guaranteed that the new iterator
places a copy of `separator` between *adjacent* `Some(_)` items. For non-fused iterators,
it is guaranteed that `intersperse` will create a new iterator that places a copy
of `separator` between `Some(_)` items, particularly just right before the subsequent
`Some(_)` item.

For example, consider the following non-fused iterator:

```text
Some(1) -> Some(2) -> None -> Some(3) -> Some(4) -> ...
```

If this non-fused iterator were to be interspersed with `0`,
then the interspersed iterator will produce:

```text
Some(1) -> Some(0) -> Some(2) -> None -> Some(0) -> Some(3) -> Some(0) ->
Some(4) -> ...
```

In case `separator` does not implement [`Clone`](../../../clone/clone-trait/clone-trait-and-additional-implementors.md) or needs to be
computed every time, use [`intersperse_with`](intersperse-with.md).

## Examples

Basic usage:

```rust
#![feature(iter_intersperse)]

let mut a = [0, 1, 2].into_iter().intersperse(100);
assert_eq!(a.next(), Some(0));   // The first element from `a`.
assert_eq!(a.next(), Some(100)); // The separator.
assert_eq!(a.next(), Some(1));   // The next element from `a`.
assert_eq!(a.next(), Some(100)); // The separator.
assert_eq!(a.next(), Some(2));   // The last element from `a`.
assert_eq!(a.next(), None);       // The iterator is finished.
```

`intersperse` can be very useful to join an iterator's items using a common element:

```rust
#![feature(iter_intersperse)]

let words = ["Hello", "World", "!"];
let hello: String = words.into_iter().intersperse(" ").collect();
assert_eq!(hello, "Hello World !");
```

Source: [`iterator.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/iter/traits/iterator.rs#L693).
