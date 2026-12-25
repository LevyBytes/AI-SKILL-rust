# `Saturating` integers: runs of zero bits with `leading_zeros` and `trailing_zeros`

Written out for `i64`; every other integer type reads its own name there. A line that names types limits what follows to them.

`u64` stands for the unsigned type of the same size.

## `trailing_zeros`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn trailing_zeros(self) -> u32
```

`impl Saturating<i64>`. Stable since 1.74.0; const since 1.74.0.

Returns the number of trailing zeros in the binary representation of `self`.

### Examples

```rust
use std::num::Saturating;

let n = Saturating(0b0101000i64);

assert_eq!(n.trailing_zeros(), 3);
```

## `leading_zeros`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn leading_zeros(self) -> u32
```

`impl Saturating<i64>`. Stable since 1.74.0; const since 1.74.0.

Returns the number of leading zeros in the binary representation of `self`.

### Examples

For the signed types:

```rust
use std::num::Saturating;

let n = Saturating(i64::MAX >> 2);

assert_eq!(n.leading_zeros(), 3);
```

For the unsigned types:

```rust
use std::num::Saturating;

let n = Saturating(u64::MAX >> 2);

assert_eq!(n.leading_zeros(), 2);
```

Source: [`saturating.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/saturating.rs#L891).
