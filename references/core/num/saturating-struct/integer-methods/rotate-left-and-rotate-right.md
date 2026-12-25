# `Saturating` integers: rotation with `rotate_left` and `rotate_right`

Written out for `i64`; every other integer type reads its own name there. A line that names types limits what follows to them.

## `rotate_left`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn rotate_left(self, n: u32) -> Self
```

`impl Saturating<i64>`. Stable since 1.74.0; const since 1.74.0.

Shifts the bits to the left by a specified amount, `n`,
saturating the truncated bits to the end of the resulting
integer.

Please note this isn't the same operation as the `<<` shifting
operator!

### Examples

For `i64`:

```rust
use std::num::Saturating;

let n: Saturating<i64> = Saturating(0x0123456789ABCDEF);
let m: Saturating<i64> = Saturating(-0x76543210FEDCBA99);

assert_eq!(n.rotate_left(32), m);
```

## `rotate_right`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn rotate_right(self, n: u32) -> Self
```

`impl Saturating<i64>`. Stable since 1.74.0; const since 1.74.0.

Shifts the bits to the right by a specified amount, `n`,
saturating the truncated bits to the beginning of the resulting
integer.

Please note this isn't the same operation as the `>>` shifting
operator!

### Examples

For `i64`:

```rust
use std::num::Saturating;

let n: Saturating<i64> = Saturating(0x0123456789ABCDEF);
let m: Saturating<i64> = Saturating(-0xFEDCBA987654322);

assert_eq!(n.rotate_right(4), m);
```

Examples for [`i8`, `i16`, `i32`, `i128`, `isize`, `u8`, `u16`, `u32`, `u64`, `u128` and `usize`](rotate-left-and-rotate-right-examples.md).

Source: [`saturating.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/saturating.rs#L891).
