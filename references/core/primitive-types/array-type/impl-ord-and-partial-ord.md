# `array`: `Ord` and `PartialOrd`

## `PartialOrd` for `[T; N]`

```rust
impl<T: PartialOrd, const N: usize> PartialOrd for [T; N]
```

Stable since 1.0.0; const is nightly-only: `const_cmp`.

Implements comparison of arrays [lexicographically](../../cmp/ord-trait/lexicographical-comparison.md#lexicographical-comparison).

## `Ord` for `[T; N]`

```rust
impl<T: Ord, const N: usize> Ord for [T; N]
```

Stable since 1.0.0; const is nightly-only: `const_cmp`.

Implements comparison of arrays [lexicographically](../../cmp/ord-trait/lexicographical-comparison.md#lexicographical-comparison).

Source: [`array`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/array/mod.rs#L409).
