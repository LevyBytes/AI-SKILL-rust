# `std::iter::TrustedLen` trait

```rust
pub unsafe trait TrustedLen: Iterator
```

`std::iter::TrustedLen`, also `core::iter::TrustedLen`. Nightly-only: `trusted_len`; const is nightly-only: `const_iter`.

An iterator that reports an accurate length using size_hint.

The iterator reports a size hint where it is either exact
(lower bound is equal to upper bound), or the upper bound is [`None`](../option/option-enum/option-enum.md).
The upper bound must only be [`None`](../option/option-enum/option-enum.md) if the actual iterator length is
larger than [`usize::MAX`](../primitive-types/integer-types/max.md#max). In that case, the lower bound must be
[`usize::MAX`](../primitive-types/integer-types/max.md#max), resulting in an [`Iterator::size_hint()`](iterator-trait/advancing/size-hint.md) of
`(usize::MAX, None)`.

The iterator must produce exactly the number of elements it reported
or diverge before reaching the end.

## When *shouldn't* an adapter be `TrustedLen`?

If an adapter makes an iterator *shorter* by a given amount, then it's
usually incorrect for that adapter to implement `TrustedLen`.  The inner
iterator might return more than `usize::MAX` items, but there's no way to
know what `k` elements less than that will be, since the `size_hint` from
the inner iterator has already saturated and lost that information.

This is why [`Skip<I>`](adapter-types/skip-and-skip-while-structs.md) isn't `TrustedLen`, even when
`I` implements `TrustedLen`.

## Safety

This trait must only be implemented when the contract is upheld. Consumers
of this trait must inspect [`Iterator::size_hint()`](iterator-trait/advancing/size-hint.md)’s upper bound.

Source: [`marker.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/iter/traits/marker.rs#L67).
