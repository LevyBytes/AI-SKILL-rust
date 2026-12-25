# `std::cmp::Ord` trait and the laws of a total order

## `core::cmp::Ord` trait

```rust
pub trait Ord: Eq + PartialOrd<Self> + PointeeSized
```

`std::cmp::Ord`, also `core::cmp::Ord`.

Stable since 1.0.0; const is nightly-only: `const_cmp`.

Trait for types that form a [total order](https://en.wikipedia.org/wiki/Total_order).

Implementations must be consistent with the [`PartialOrd`](../partial-ord-trait/partial-ord-trait-and-corollaries.md) implementation, and ensure `max`,
`min`, and `clamp` are consistent with `cmp`:

- `partial_cmp(a, b) == Some(cmp(a, b))`.
- `max(a, b) == max_by(a, b, cmp)` (ensured by the default implementation).
- `min(a, b) == min_by(a, b, cmp)` (ensured by the default implementation).
- For `a.clamp(min, max)`, see the [method docs](clamp-and-clamp-to.md#clamp) (ensured by the default
  implementation).

[Violating these requirements is a logic error that `unsafe` code must expect](../partial-eq-trait/partial-eq-trait.md).

## Corollaries

From the above and the requirements of `PartialOrd`, it follows that for all `a`, `b` and `c`:

- exactly one of `a < b`, `a == b` or `a > b` is true; and
- `<` is transitive: `a < b` and `b < c` implies `a < c`. The same must hold for both `==` and
  `>`.

Mathematically speaking, the `<` operator defines a strict [weak order](https://en.wikipedia.org/wiki/Weak_ordering). In cases where `==`
conforms to mathematical equality, it also defines a strict [total order](https://en.wikipedia.org/wiki/Total_order).

Source: [`cmp.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/cmp.rs#L1045).
