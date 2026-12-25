# `RangeInclusive`: `new`

```rust
pub const fn new(start: Idx, end: Idx) -> Self
```

`impl<Idx> RangeInclusive<Idx>`. Stable since 1.27.0; const since 1.32.0.

Creates a new inclusive range. Equivalent to writing `start..=end`.

## Examples

```rust
use std::ops::RangeInclusive;

assert_eq!(3..=5, RangeInclusive::new(3, 5));
```

Source: [`range.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ops/range.rs#L400).
