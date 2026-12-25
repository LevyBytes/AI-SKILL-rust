# `Option`: comparison operators and `PartialOrd`

## Comparison operators

If `T` implements [`PartialOrd`](../cmp/partial-ord-trait/partial-ord-trait-and-corollaries.md) then [`Option<T>`](option-enum/option-enum.md) will derive its
[`PartialOrd`](../cmp/partial-ord-trait/partial-ord-trait-and-corollaries.md) implementation.  With this order, [`None`](option-enum/option-enum.md) compares as
less than any [`Some`](option-enum/option-enum.md), and two [`Some`](option-enum/option-enum.md) compare the same way as their
contained values would in `T`.  If `T` also implements
[`Ord`](../cmp/ord-trait/ord-trait-and-corollaries.md), then so does [`Option<T>`](option-enum/option-enum.md).

```rust
assert!(None < Some(0));
assert!(Some(0) < Some(1));
```

## `PartialOrd` for `Option<T>`

```rust
impl<T: PartialOrd> PartialOrd for Option<T> {
    fn partial_cmp(&self, other: &Self) -> Option<Ordering>;
}
```

Stable since 1.0.0; const is nightly-only: `const_cmp`.

See [the documentation](#comparison-operators) for details.
[`None`](option-enum/option-enum.md) always compares less than any [`Some`](option-enum/option-enum.md)

Source: [`option.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/option.rs).
