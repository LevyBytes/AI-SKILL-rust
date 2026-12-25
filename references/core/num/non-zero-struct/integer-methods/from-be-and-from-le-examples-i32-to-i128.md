# `NonZero` integers: examples of `from_be` and `from_le` for `i32` and `i128`

## `from_be` for `i32`

```rust
#![feature(nonzero_bitwise)]
# use std::num::NonZero;
use std::num::NonZeroI32;
#
# fn main() { test().unwrap(); }
# fn test() -> Option<()> {
let n = NonZero::new(0x1Ai32)?;

if cfg!(target_endian = "big") {
    assert_eq!(NonZeroI32::from_be(n), n)
} else {
    assert_eq!(NonZeroI32::from_be(n), n.swap_bytes())
}
# Some(())
# }
```

## `from_le` for `i32`

```rust
#![feature(nonzero_bitwise)]
# use std::num::NonZero;
use std::num::NonZeroI32;
#
# fn main() { test().unwrap(); }
# fn test() -> Option<()> {
let n = NonZero::new(0x1Ai32)?;

if cfg!(target_endian = "little") {
    assert_eq!(NonZeroI32::from_le(n), n)
} else {
    assert_eq!(NonZeroI32::from_le(n), n.swap_bytes())
}
# Some(())
# }
```

## `from_be` for `i128`

```rust
#![feature(nonzero_bitwise)]
# use std::num::NonZero;
use std::num::NonZeroI128;
#
# fn main() { test().unwrap(); }
# fn test() -> Option<()> {
let n = NonZero::new(0x1Ai128)?;

if cfg!(target_endian = "big") {
    assert_eq!(NonZeroI128::from_be(n), n)
} else {
    assert_eq!(NonZeroI128::from_be(n), n.swap_bytes())
}
# Some(())
# }
```

## `from_le` for `i128`

```rust
#![feature(nonzero_bitwise)]
# use std::num::NonZero;
use std::num::NonZeroI128;
#
# fn main() { test().unwrap(); }
# fn test() -> Option<()> {
let n = NonZero::new(0x1Ai128)?;

if cfg!(target_endian = "little") {
    assert_eq!(NonZeroI128::from_le(n), n)
} else {
    assert_eq!(NonZeroI128::from_le(n), n.swap_bytes())
}
# Some(())
# }
```

Source: [`nonzero.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/nonzero.rs#L2558).
