# Float types: examples of `to_be_bytes` for `f16`, `f32` and `f128`

## `to_be_bytes` for `f16`

```rust
#![feature(f16)]
# #[cfg(target_has_reliable_f16)] {

let bytes = 12.5f16.to_be_bytes();
assert_eq!(bytes, [0x4a, 0x40]);
# }
```

## `to_be_bytes` for `f32`

```rust
let bytes = 12.5f32.to_be_bytes();
assert_eq!(bytes, [0x41, 0x48, 0x00, 0x00]);
```

## `to_be_bytes` for `f128`

```rust
#![feature(f128)]

let bytes = 12.5f128.to_be_bytes();
assert_eq!(
    bytes,
    [0x40, 0x02, 0x90, 0x00, 0x00, 0x00, 0x00, 0x00,
     0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00]
);
```

Source: [`f16.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f16.rs#L1216), [`f32.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f32.rs#L1410), [`f64.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f64.rs#L1388), [`f128.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f128.rs#L1222).
