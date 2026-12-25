# `Iterator`: `count`

```rust
fn count(self) -> usize
where
    Self: Sized,
```

Provided. Stable since 1.0.0; const is nightly-only: `const_iter`.

Consumes the iterator, counting the number of iterations and returning it.

This method will call [`next`](../advancing/next.md) repeatedly until [`None`](../../../option/option-enum/option-enum.md) is encountered,
returning the number of times it saw [`Some`](../../../option/option-enum/option-enum.md). Note that [`next`](../advancing/next.md) has to be
called at least once even if the iterator does not have any elements.

## Overflow Behavior

The method does no guarding against overflows, so counting elements of
an iterator with more than [`usize::MAX`](../../../primitive-types/integer-types/max.md#max) elements either produces the
wrong result or panics. If overflow checks are enabled, a panic is
guaranteed.

## Panics

This function might panic if the iterator has more than [`usize::MAX`](../../../primitive-types/integer-types/max.md#max)
elements.

## Examples

```rust
let a = [1, 2, 3];
assert_eq!(a.iter().count(), 3);

let a = [1, 2, 3, 4, 5];
assert_eq!(a.iter().count(), 5);
```

Source: [`iterator.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/iter/traits/iterator.rs#L224).
