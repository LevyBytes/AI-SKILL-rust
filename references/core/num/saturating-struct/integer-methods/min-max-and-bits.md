# `Saturating` integers: range and size with `MIN`, `MAX` and `BITS`

Written out for `i64`; every other integer type reads its own name there. A line that names types limits what follows to them.

## `MIN`

```rust
pub const MIN: Self
```

`impl Saturating<i64>`. Stable since 1.74.0.

Returns the smallest value that can be represented by this integer type.

### Examples

```rust
use std::num::Saturating;

assert_eq!(<Saturating<i64>>::MIN, Saturating(i64::MIN));
```

## `MAX`

```rust
pub const MAX: Self
```

`impl Saturating<i64>`. Stable since 1.74.0.

Returns the largest value that can be represented by this integer type.

### Examples

```rust
use std::num::Saturating;

assert_eq!(<Saturating<i64>>::MAX, Saturating(i64::MAX));
```

## `BITS`

```rust
pub const BITS: u32 = i64::BITS
```

`impl Saturating<i64>`. Stable since 1.74.0.

Returns the size of this integer type in bits.

### Examples

```rust
use std::num::Saturating;

assert_eq!(<Saturating<i64>>::BITS, i64::BITS);
```

Source: [`saturating.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/saturating.rs#L891).
