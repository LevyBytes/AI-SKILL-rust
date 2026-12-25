# `OneSidedRange` trait and `OneSidedRangeBound` enum

## `OneSidedRange` trait

```rust
pub trait OneSidedRange<T>: RangeBounds<T>
```

`std::ops::OneSidedRange`, also `core::ops::OneSidedRange`. Nightly-only: `one_sided_range`; const is nightly-only: `const_range`.

`OneSidedRange` is implemented for built-in range types that are unbounded
on one side. For example, `a..`, `..b` and `..=c` implement `OneSidedRange`,
but `..`, `d..e`, and `f..=g` do not.

Types that implement `OneSidedRange<T>` must return `Bound::Unbounded`
from one of `RangeBounds::start_bound` or `RangeBounds::end_bound`.

### `bound`

```rust
fn bound(self) -> (OneSidedRangeBound, T)
```

Required. Nightly-only: `one_sided_range`; const is nightly-only: `const_range`.

An internal-only helper function for `split_off` and
`split_off_mut` that returns the bound of the one-sided range.

## `OneSidedRangeBound` enum

```rust
pub enum OneSidedRangeBound {
    StartInclusive,
    End,
    EndInclusive,
}
```

`std::ops::OneSidedRangeBound`, also `core::ops::OneSidedRangeBound`. Nightly-only: `one_sided_range`.

An internal helper for `split_off` functions indicating
which end a `OneSidedRange` is bounded on.

### Variants

- **`StartInclusive`**: The range is bounded inclusively from below and is unbounded above.
- **`End`**: The range is bounded exclusively from above and is unbounded below.
- **`EndInclusive`**: The range is bounded inclusively from above and is unbounded below.

Source: [`range.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ops/range.rs#L1337).
