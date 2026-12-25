# Integer types: rotation with `rotate_left` and `rotate_right`

Written out for `i64`; every other integer type reads its own name there. A line that names types limits what follows to them.

`u64` stands for the unsigned type of the same size.

## `rotate_left`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn rotate_left(self, n: u32) -> Self
```

`impl i64`. Stable since 1.0.0; const since 1.32.0.

Shifts the bits to the left by a specified amount, `n`,
wrapping the truncated bits to the end of the resulting integer.

`rotate_left(n)` is equivalent to applying `rotate_left(1)` a total of `n` times. In
particular, a rotation by the number of bits in `self` returns the input value
unchanged.

Please note this isn't the same operation as the `<<` shifting operator!

### Examples

For `i64`, `isize`, `u64` and `usize`:

```rust
let n = 0x0aa00000000006e1i64;
let m = 0x00000000006e10aa;

assert_eq!(n.rotate_left(12), m);
assert_eq!(n.rotate_left(1024), n);
```

## `rotate_right`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn rotate_right(self, n: u32) -> Self
```

`impl i64`. Stable since 1.0.0; const since 1.32.0.

Shifts the bits to the right by a specified amount, `n`,
wrapping the truncated bits to the beginning of the resulting
integer.

`rotate_right(n)` is equivalent to applying `rotate_right(1)` a total of `n` times. In
particular, a rotation by the number of bits in `self` returns the input value
unchanged.

Please note this isn't the same operation as the `>>` shifting operator!

### Examples

For `i64`:

```rust
let n = 0x00000000006e10aai64;
let m = 0x0aa00000000006e1;

assert_eq!(n.rotate_right(12), m);
assert_eq!(n.rotate_right(1024), n);
```

Examples for other types: [`i8`, `i16`, `i32`, `i128`, `u32` and `u128`](rotate-left-and-rotate-right-examples-i8-to-u128.md), [`isize`](rotate-left-and-rotate-right-examples-isize.md), [`u8`, `u16`, `u64` and `usize`](rotate-left-and-rotate-right-examples-u8-to-usize.md).

Source: [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs#L383).
