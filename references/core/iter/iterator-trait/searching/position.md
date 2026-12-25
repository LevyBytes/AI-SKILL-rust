# `Iterator`: `position`

```rust
fn position<P>(&mut self, predicate: P) -> Option<usize>
where
    Self: Sized,
    P: FnMut(Self::Item) -> bool,
```

Provided. Stable since 1.0.0.

Searches for an element in an iterator, returning its index.

`position()` takes a closure that returns `true` or `false`. It applies
this closure to each element of the iterator, and if one of them
returns `true`, then `position()` returns [`Some(index)`](../../../option/option-enum/option-enum.md). If all of
them return `false`, it returns [`None`](../../../option/option-enum/option-enum.md).

`position()` is short-circuiting; in other words, it will stop
processing as soon as it finds a `true`.

## Overflow Behavior

The method does no guarding against overflows, so if there are more
than [`usize::MAX`](../../../primitive-types/integer-types/max.md#max) non-matching elements, it either produces the wrong
result or panics. If overflow checks are enabled, a panic is
guaranteed.

## Panics

This function might panic if the iterator has more than `usize::MAX`
non-matching elements.

## Examples

Basic usage:

```rust
let a = [1, 2, 3];

assert_eq!(a.into_iter().position(|x| x == 2), Some(1));

assert_eq!(a.into_iter().position(|x| x == 5), None);
```

Stopping at the first `true`:

```rust
let a = [1, 2, 3, 4];

let mut iter = a.into_iter();

assert_eq!(iter.position(|x| x >= 2), Some(1));

// we can still use `iter`, as there are more elements.
assert_eq!(iter.next(), Some(3));

// The returned index depends on iterator state
assert_eq!(iter.position(|x| x == 4), Some(0));

```

Source: [`iterator.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/iter/traits/iterator.rs#L3132).
