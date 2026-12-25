# `NonZero` integers: examples of `from_be` and `from_le` for `u128` and `usize`

## `from_be` for `u128`

```rust
#![feature(nonzero_bitwise)]
# use std::num::NonZero;
use std::num::NonZeroU128;
#
# fn main() { test().unwrap(); }
# fn test() -> Option<()> {
let n = NonZero::new(0x1Au128)?;

if cfg!(target_endian = "big") {
    assert_eq!(NonZeroU128::from_be(n), n)
} else {
    assert_eq!(NonZeroU128::from_be(n), n.swap_bytes())
}
# Some(())
# }
```

## `from_le` for `u128`

```rust
#![feature(nonzero_bitwise)]
# use std::num::NonZero;
use std::num::NonZeroU128;
#
# fn main() { test().unwrap(); }
# fn test() -> Option<()> {
let n = NonZero::new(0x1Au128)?;

if cfg!(target_endian = "little") {
    assert_eq!(NonZeroU128::from_le(n), n)
} else {
    assert_eq!(NonZeroU128::from_le(n), n.swap_bytes())
}
# Some(())
# }
```

## `from_be` for `usize`

```rust
#![feature(nonzero_bitwise)]
# use std::num::NonZero;
use std::num::NonZeroUsize;
#
# fn main() { test().unwrap(); }
# fn test() -> Option<()> {
let n = NonZero::new(0x1Ausize)?;

if cfg!(target_endian = "big") {
    assert_eq!(NonZeroUsize::from_be(n), n)
} else {
    assert_eq!(NonZeroUsize::from_be(n), n.swap_bytes())
}
# Some(())
# }
```

## `from_le` for `usize`

```rust
#![feature(nonzero_bitwise)]
# use std::num::NonZero;
use std::num::NonZeroUsize;
#
# fn main() { test().unwrap(); }
# fn test() -> Option<()> {
let n = NonZero::new(0x1Ausize)?;

if cfg!(target_endian = "little") {
    assert_eq!(NonZeroUsize::from_le(n), n)
} else {
    assert_eq!(NonZeroUsize::from_le(n), n.swap_bytes())
}
# Some(())
# }
```

Source: [`nonzero.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/nonzero.rs#L2558).
