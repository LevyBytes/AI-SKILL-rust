# Float types: examples of `from_ne_bytes` for `f16`, `f32` and `f128`

## `from_ne_bytes` for `f16`

```rust
#![feature(f16)]
# #[cfg(target_has_reliable_f16)] {

let value = f16::from_ne_bytes(if cfg!(target_endian = "big") {
    [0x4a, 0x40]
} else {
    [0x40, 0x4a]
});
assert_eq!(value, 12.5);
# }
```

## `from_ne_bytes` for `f32`

```rust
let value = f32::from_ne_bytes(if cfg!(target_endian = "big") {
    [0x41, 0x48, 0x00, 0x00]
} else {
    [0x00, 0x00, 0x48, 0x41]
});
assert_eq!(value, 12.5);
```

## `from_ne_bytes` for `f128`

```rust
#![feature(f128)]
# #[cfg(target_has_reliable_f128)] {

let value = f128::from_ne_bytes(if cfg!(target_endian = "big") {
    [0x40, 0x02, 0x90, 0x00, 0x00, 0x00, 0x00, 0x00,
     0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00]
} else {
    [0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00,
     0x00, 0x00, 0x00, 0x00, 0x00, 0x90, 0x02, 0x40]
});
assert_eq!(value, 12.5);
# }
```

Source: [`f16.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f16.rs#L1297), [`f32.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f32.rs#L1484), [`f64.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f64.rs#L1462), [`f128.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f128.rs#L1308).
