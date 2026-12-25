# Integer types: decimal text in a caller's `NumBuffer` with `format_into`

Written out for `i64`; every other integer type reads its own name there. A line that names types limits what follows to them.

`u64` stands for the unsigned type of the same size.

```rust
pub fn format_into(self, buf: &mut NumBuffer<Self>) -> &str
```

`impl i64`. Stable since 1.98.0.

For the signed types:

Formats this integer as a signed decimal number, using the memory pointed to by
`buf` as storage for the returned string slice.

For the unsigned types:

Formats this integer as an unsigned decimal number, using the memory pointed to by
`buf` as storage for the returned string slice.

For all these types:

This method can be used to convert integers to strings without involving the
dynamic dispatch that using [`Display`](../../../fmt/display-trait.md) would.
This may be more efficient in situations where [`fmt`](../../../fmt/display-trait.md) is not otherwise used.

## Examples

For `i8`, `i16`, `i32`, `i64`, `isize`, `u8`, `u16`, `u32`, `u64` and `usize`:

```rust
use core::fmt::NumBuffer;

let n = 0i64;
let mut buf = NumBuffer::new();
assert_eq!(n.format_into(&mut buf), "0");

let n1 = 32i64;
assert_eq!(n1.format_into(&mut buf), "32");

let n2 = i64 :: MAX;
assert_eq!(n2.format_into(&mut buf), i64 :: MAX.to_string());
```

Examples for [`i128` and `u128`](format-into-examples.md).

Source: [`num.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/fmt/num.rs#L606).
