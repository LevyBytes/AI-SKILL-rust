# Integer types: deprecated `max_value`

Written out for `i64`; every other integer type reads its own name there. A line that names types limits what follows to them.

## `max_value`

```rust
pub const fn max_value() -> Self
```

`impl i64`. Stable since 1.0.0; const since 1.32.0. Deprecated since 1.99.0: replaced by the `MAX` associated constant on this type.

New code should prefer to use
[`i64::MAX`](max.md#max) instead.

Returns the largest value that can be represented by this integer type.

Source: [`primitive_docs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/primitive_docs.rs#L1397), [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs), [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs#L483).
