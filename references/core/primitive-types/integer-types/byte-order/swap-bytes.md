# Integer types: `swap_bytes`

Written out for `i64`; every other integer type reads its own name there. A line that names types limits what follows to them.

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn swap_bytes(self) -> Self
```

`impl i64`. Stable since 1.0.0; const since 1.32.0.

Reverses the byte order of the integer.

## Examples

For `i64` and `isize`:

```rust
let n = 0x1234567890123456i64;

let m = n.swap_bytes();

assert_eq!(m, 0x5634129078563412);
```

Examples for other types: [`i8`, `i16`, `i32` and `i128`](swap-bytes-examples-i8-to-i128.md), [`u8`, `u16`, `u32`, `u64`, `u128` and `usize`](swap-bytes-examples-u8-to-usize.md).

Source: [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs#L383).
