# `NonZero` integers: examples of `from_be` and `from_le` for `isize`

## `from_be` for `isize`

```rust
#![feature(nonzero_bitwise)]
# use std::num::NonZero;
use std::num::NonZeroIsize;
#
# fn main() { test().unwrap(); }
# fn test() -> Option<()> {
let n = NonZero::new(0x1Aisize)?;

if cfg!(target_endian = "big") {
    assert_eq!(NonZeroIsize::from_be(n), n)
} else {
    assert_eq!(NonZeroIsize::from_be(n), n.swap_bytes())
}
# Some(())
# }
```

## `from_le` for `isize`

```rust
#![feature(nonzero_bitwise)]
# use std::num::NonZero;
use std::num::NonZeroIsize;
#
# fn main() { test().unwrap(); }
# fn test() -> Option<()> {
let n = NonZero::new(0x1Aisize)?;

if cfg!(target_endian = "little") {
    assert_eq!(NonZeroIsize::from_le(n), n)
} else {
    assert_eq!(NonZeroIsize::from_le(n), n.swap_bytes())
}
# Some(())
# }
```

Source: [`nonzero.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/nonzero.rs#L2558).
