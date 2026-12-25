# `str`: `Ord` and `PartialOrd`

## `Ord` for `str`

```rust
impl Ord for str
```

Stable since 1.0.0; const is nightly-only: `const_cmp`.

Implements ordering of strings.

Strings are ordered  [lexicographically](../../cmp/ord-trait/lexicographical-comparison.md#lexicographical-comparison) by their byte values. This orders Unicode code
points based on their positions in the code charts. This is not necessarily the same as
"alphabetical" order, which varies by language and locale. Sorting strings according to
culturally-accepted standards requires locale-specific data that is outside the scope of
the `str` type.

## `PartialOrd` for `str`

```rust
impl PartialOrd for str
```

Stable since 1.0.0; const is nightly-only: `const_cmp`.

Implements comparison operations on strings.

Strings are compared [lexicographically](../../cmp/ord-trait/lexicographical-comparison.md#lexicographical-comparison) by their byte values. This compares Unicode code
points based on their positions in the code charts. This is not necessarily the same as
"alphabetical" order, which varies by language and locale. Comparing strings according to
culturally-accepted standards requires locale-specific data that is outside the scope of
the `str` type.

Source: [`traits.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/str/traits.rs#L19).
