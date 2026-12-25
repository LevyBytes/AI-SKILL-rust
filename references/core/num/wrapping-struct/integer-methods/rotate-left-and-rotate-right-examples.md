# `Wrapping` integers: examples of `rotate_left` and `rotate_right` for `i8`, `i16`, `i32`, `i128`, `isize`, `u8`, `u16`, `u32`, `u64`, `u128` and `usize`

## `rotate_left` for `i8`, `i16`, `i32`, `i128`, `isize`, `u8`, `u16`, `u32`, `u128` and `usize`

```rust
#![feature(wrapping_int_impl)]
use std::num::Wrapping;

let n: Wrapping<i64> = Wrapping(0x0123456789ABCDEF);
let m: Wrapping<i64> = Wrapping(-0x76543210FEDCBA99);

assert_eq!(n.rotate_left(32), m);
```

## `rotate_right` for `i8`, `i16`, `i32`, `i128`, `isize`, `u8`, `u16`, `u32`, `u128` and `usize`

```rust
#![feature(wrapping_int_impl)]
use std::num::Wrapping;

let n: Wrapping<i64> = Wrapping(0x0123456789ABCDEF);
let m: Wrapping<i64> = Wrapping(-0xFEDCBA987654322);

assert_eq!(n.rotate_right(4), m);
```

## `rotate_left` for `u64`

```rust
#![feature(wrapping_int_impl)]
use std::num::Wrapping;

let n: Wrapping<i64> = Wrapping(0x0123456789ABCDEF);
let m: Wrapping<i64> = Wrapping(-0x76543210FEDCBA99);

assert_eq!(n.rotate_left(32), m);
```

## `rotate_right` for `u64`

```rust
#![feature(wrapping_int_impl)]
use std::num::Wrapping;

let n: Wrapping<i64> = Wrapping(0x0123456789ABCDEF);
let m: Wrapping<i64> = Wrapping(-0xFEDCBA987654322);

assert_eq!(n.rotate_right(4), m);
```

Source: [`wrapping.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/wrapping.rs#L940).
