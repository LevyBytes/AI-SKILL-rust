# `Saturating` integers: counting bits with `count_ones` and `count_zeros`

Written out for `i64`; every other integer type reads its own name there. A line that names types limits what follows to them.

## `count_ones`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn count_ones(self) -> u32
```

`impl Saturating<i64>`. Stable since 1.74.0; const since 1.74.0.

Returns the number of ones in the binary representation of `self`.

### Examples

```rust
use std::num::Saturating;

let n = Saturating(0b01001100i64);

assert_eq!(n.count_ones(), 3);
```

## `count_zeros`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn count_zeros(self) -> u32
```

`impl Saturating<i64>`. Stable since 1.74.0; const since 1.74.0.

Returns the number of zeros in the binary representation of `self`.

### Examples

```rust
use std::num::Saturating;

assert_eq!(Saturating(!0i64).count_zeros(), 0);
```

Source: [`saturating.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/saturating.rs#L891).
