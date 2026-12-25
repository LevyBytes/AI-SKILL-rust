# `Iterator`: `enumerate`

```rust
fn enumerate(self) -> Enumerate<Self>
where
    Self: Sized,
```

Provided. Stable since 1.0.0; const is nightly-only: `const_iter`.

Creates an iterator which gives the current iteration count as well as
the next value.

The iterator returned yields pairs `(i, val)`, where `i` is the
current index of iteration and `val` is the value returned by the
iterator.

`enumerate()` keeps its count as a [`usize`](../../../primitive-types/integer-types/unsigned-types.md). If you want to count by a
different sized integer, the [`zip`](zip.md) function provides similar
functionality.

## Overflow Behavior

The method does no guarding against overflows, so enumerating more than
[`usize::MAX`](../../../primitive-types/integer-types/max.md#max) elements either produces the wrong result or panics. If
overflow checks are enabled, a panic is guaranteed.

## Panics

The returned iterator might panic if the to-be-returned index would
overflow a [`usize`](../../../primitive-types/integer-types/unsigned-types.md).

## Examples

```rust
let a = ['a', 'b', 'c'];

let mut iter = a.into_iter().enumerate();

assert_eq!(iter.next(), Some((0, 'a')));
assert_eq!(iter.next(), Some((1, 'b')));
assert_eq!(iter.next(), Some((2, 'c')));
assert_eq!(iter.next(), None);
```

Source: [`iterator.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/iter/traits/iterator.rs#L1044).
