# `core::pat` module and the `RangePattern` trait

## `pat` module

Module `core::pat`. Nightly-only: `pattern_type_macro`.

Helper module for exporting the `pattern_type` macro

## `RangePattern` trait

```rust
pub trait RangePattern
```

`core::pat::RangePattern`. Nightly-only: `pattern_type_range_trait`; const is nightly-only: `pattern_type_range_trait`.

A trait implemented for integer types and `char`.
Useful in the future for generic pattern types, but
used right now to simplify ast lowering of pattern type ranges.

### `MIN`

```rust
const MIN: Self
```

Required. Nightly-only: `pattern_type_range_trait`.

Trait version of the inherent `MIN` assoc const.

### `MAX`

```rust
const MAX: Self
```

Required. Nightly-only: `pattern_type_range_trait`.

Trait version of the inherent `MIN` assoc const.

### `sub_one`

```rust
fn sub_one(self) -> Self
```

Required. Nightly-only: `pattern_type_range_trait`; const is nightly-only: `pattern_type_range_trait`.

A compile-time helper to subtract 1 for exclusive ranges.

Source: [`pat.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/pat.rs).
