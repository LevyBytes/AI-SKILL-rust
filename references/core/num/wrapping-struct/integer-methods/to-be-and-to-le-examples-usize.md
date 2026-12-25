# `Wrapping` integers: examples of `to_be` and `to_le` for `usize`

## `to_be` for `usize`

```rust
#![feature(wrapping_int_impl)]
use std::num::Wrapping;

let n = Wrapping(0x1Ausize);

if cfg!(target_endian = "big") {
    assert_eq!(n.to_be(), n)
} else {
    assert_eq!(n.to_be(), n.swap_bytes())
}
```

## `to_le` for `usize`

```rust
#![feature(wrapping_int_impl)]
use std::num::Wrapping;

let n = Wrapping(0x1Ausize);

if cfg!(target_endian = "little") {
    assert_eq!(n.to_le(), n)
} else {
    assert_eq!(n.to_le(), n.swap_bytes())
}
```

Source: [`wrapping.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/wrapping.rs#L940).
