# `NonZero` integers: examples of `rotate_right` and `rotate_left` for `i32`, `i128`, `isize`, `u32` and `u128`

## `rotate_right` for `i32` and `u32`

```rust
#![feature(nonzero_bitwise)]
# use std::num::NonZero;
#
# fn main() { test().unwrap(); }
# fn test() -> Option<()> {
let n = NonZero::new(0xb301i32)?;
let m = NonZero::new(0x10000b3)?;

assert_eq!(n.rotate_right(8), m);
# Some(())
# }
```

## `rotate_left` for `i128` and `u128`

```rust
#![feature(nonzero_bitwise)]
# use std::num::NonZero;
#
# fn main() { test().unwrap(); }
# fn test() -> Option<()> {
let n = NonZero::new(0x13f40000000000000000000000004f76i128)?;
let m = NonZero::new(0x4f7613f4)?;

assert_eq!(n.rotate_left(16), m);
# Some(())
# }
```

## `rotate_right` for `i128` and `u128`

```rust
#![feature(nonzero_bitwise)]
# use std::num::NonZero;
#
# fn main() { test().unwrap(); }
# fn test() -> Option<()> {
let n = NonZero::new(0x4f7613f4i128)?;
let m = NonZero::new(0x13f40000000000000000000000004f76)?;

assert_eq!(n.rotate_right(16), m);
# Some(())
# }
```

## `rotate_right` for `isize`

```rust
#![feature(nonzero_bitwise)]
# use std::num::NonZero;
#
# fn main() { test().unwrap(); }
# fn test() -> Option<()> {
let n = NonZero::new(0x6e10aaisize)?;
let m = NonZero::new(0xaa00000000006e1)?;

assert_eq!(n.rotate_right(12), m);
# Some(())
# }
```

Source: [`nonzero.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/nonzero.rs#L2558).
