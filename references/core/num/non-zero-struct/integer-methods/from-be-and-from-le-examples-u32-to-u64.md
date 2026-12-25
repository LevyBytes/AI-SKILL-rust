# `NonZero` integers: examples of `from_be` and `from_le` for `u32` and `u64`

## `from_be` for `u32`

```rust
#![feature(nonzero_bitwise)]
# use std::num::NonZero;
use std::num::NonZeroU32;
#
# fn main() { test().unwrap(); }
# fn test() -> Option<()> {
let n = NonZero::new(0x1Au32)?;

if cfg!(target_endian = "big") {
    assert_eq!(NonZeroU32::from_be(n), n)
} else {
    assert_eq!(NonZeroU32::from_be(n), n.swap_bytes())
}
# Some(())
# }
```

## `from_le` for `u32`

```rust
#![feature(nonzero_bitwise)]
# use std::num::NonZero;
use std::num::NonZeroU32;
#
# fn main() { test().unwrap(); }
# fn test() -> Option<()> {
let n = NonZero::new(0x1Au32)?;

if cfg!(target_endian = "little") {
    assert_eq!(NonZeroU32::from_le(n), n)
} else {
    assert_eq!(NonZeroU32::from_le(n), n.swap_bytes())
}
# Some(())
# }
```

## `from_be` for `u64`

```rust
#![feature(nonzero_bitwise)]
# use std::num::NonZero;
use std::num::NonZeroU64;
#
# fn main() { test().unwrap(); }
# fn test() -> Option<()> {
let n = NonZero::new(0x1Au64)?;

if cfg!(target_endian = "big") {
    assert_eq!(NonZeroU64::from_be(n), n)
} else {
    assert_eq!(NonZeroU64::from_be(n), n.swap_bytes())
}
# Some(())
# }
```

## `from_le` for `u64`

```rust
#![feature(nonzero_bitwise)]
# use std::num::NonZero;
use std::num::NonZeroU64;
#
# fn main() { test().unwrap(); }
# fn test() -> Option<()> {
let n = NonZero::new(0x1Au64)?;

if cfg!(target_endian = "little") {
    assert_eq!(NonZeroU64::from_le(n), n)
} else {
    assert_eq!(NonZeroU64::from_le(n), n.swap_bytes())
}
# Some(())
# }
```

Source: [`nonzero.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/nonzero.rs#L2558).
