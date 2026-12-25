# `NonZero` integers: examples of `from_be` and `from_le` for `u8` and `u16`

## `from_be` for `u8`

```rust
#![feature(nonzero_bitwise)]
# use std::num::NonZero;
use std::num::NonZeroU8;
#
# fn main() { test().unwrap(); }
# fn test() -> Option<()> {
let n = NonZero::new(0x1Au8)?;

if cfg!(target_endian = "big") {
    assert_eq!(NonZeroU8::from_be(n), n)
} else {
    assert_eq!(NonZeroU8::from_be(n), n.swap_bytes())
}
# Some(())
# }
```

## `from_le` for `u8`

```rust
#![feature(nonzero_bitwise)]
# use std::num::NonZero;
use std::num::NonZeroU8;
#
# fn main() { test().unwrap(); }
# fn test() -> Option<()> {
let n = NonZero::new(0x1Au8)?;

if cfg!(target_endian = "little") {
    assert_eq!(NonZeroU8::from_le(n), n)
} else {
    assert_eq!(NonZeroU8::from_le(n), n.swap_bytes())
}
# Some(())
# }
```

## `from_be` for `u16`

```rust
#![feature(nonzero_bitwise)]
# use std::num::NonZero;
use std::num::NonZeroU16;
#
# fn main() { test().unwrap(); }
# fn test() -> Option<()> {
let n = NonZero::new(0x1Au16)?;

if cfg!(target_endian = "big") {
    assert_eq!(NonZeroU16::from_be(n), n)
} else {
    assert_eq!(NonZeroU16::from_be(n), n.swap_bytes())
}
# Some(())
# }
```

## `from_le` for `u16`

```rust
#![feature(nonzero_bitwise)]
# use std::num::NonZero;
use std::num::NonZeroU16;
#
# fn main() { test().unwrap(); }
# fn test() -> Option<()> {
let n = NonZero::new(0x1Au16)?;

if cfg!(target_endian = "little") {
    assert_eq!(NonZeroU16::from_le(n), n)
} else {
    assert_eq!(NonZeroU16::from_le(n), n.swap_bytes())
}
# Some(())
# }
```

Source: [`nonzero.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/nonzero.rs#L2558).
