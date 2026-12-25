# Float types: examples of `to_le_bytes` for `f16`, `f32` and `f128`

## `to_le_bytes` for `f16`

```rust
#![feature(f16)]
# #[cfg(target_has_reliable_f16)] {

let bytes = 12.5f16.to_le_bytes();
assert_eq!(bytes, [0x40, 0x4a]);
# }
```

## `to_le_bytes` for `f32`

```rust
let bytes = 12.5f32.to_le_bytes();
assert_eq!(bytes, [0x00, 0x00, 0x48, 0x41]);
```

## `to_le_bytes` for `f128`

```rust
#![feature(f128)]

let bytes = 12.5f128.to_le_bytes();
assert_eq!(
    bytes,
    [0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00,
     0x00, 0x00, 0x00, 0x00, 0x00, 0x90, 0x02, 0x40]
);
```

Source: [`f16.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f16.rs#L1216), [`f32.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f32.rs#L1410), [`f64.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f64.rs#L1388), [`f128.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f128.rs#L1222).
