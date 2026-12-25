# `NonZero` integers: examples of `swap_bytes` for `i8`, `i16`, `i32`, `i128`, `u8`, `u16`, `u32` and `u128`

## Examples for `i8` and `u8`

```rust
#![feature(nonzero_bitwise)]
# use std::num::NonZero;
#
# fn main() { test().unwrap(); }
# fn test() -> Option<()> {
let n = NonZero::new(0x12i8)?;
let m = n.swap_bytes();

assert_eq!(m, NonZero::new(0x12)?);
# Some(())
# }
```

## Examples for `i16` and `u16`

```rust
#![feature(nonzero_bitwise)]
# use std::num::NonZero;
#
# fn main() { test().unwrap(); }
# fn test() -> Option<()> {
let n = NonZero::new(0x1234i16)?;
let m = n.swap_bytes();

assert_eq!(m, NonZero::new(0x3412)?);
# Some(())
# }
```

## Examples for `i32` and `u32`

```rust
#![feature(nonzero_bitwise)]
# use std::num::NonZero;
#
# fn main() { test().unwrap(); }
# fn test() -> Option<()> {
let n = NonZero::new(0x12345678i32)?;
let m = n.swap_bytes();

assert_eq!(m, NonZero::new(0x78563412)?);
# Some(())
# }
```

## Examples for `i128` and `u128`

```rust
#![feature(nonzero_bitwise)]
# use std::num::NonZero;
#
# fn main() { test().unwrap(); }
# fn test() -> Option<()> {
let n = NonZero::new(0x12345678901234567890123456789012i128)?;
let m = n.swap_bytes();

assert_eq!(m, NonZero::new(0x12907856341290785634129078563412)?);
# Some(())
# }
```

Source: [`nonzero.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/nonzero.rs#L2558).
