# Integer types: examples of `to_be_bytes` for `u8`, `u16`, `u32` and `u128`

## `to_be_bytes` for `u8`

```rust
let bytes = 0x12u8.to_be_bytes();
assert_eq!(bytes, [0x12]);
```

## `to_be_bytes` for `u16`

```rust
let bytes = 0x1234u16.to_be_bytes();
assert_eq!(bytes, [0x12, 0x34]);
```

## `to_be_bytes` for `u32`

```rust
let bytes = 0x12345678u32.to_be_bytes();
assert_eq!(bytes, [0x12, 0x34, 0x56, 0x78]);
```

## `to_be_bytes` for `u128`

```rust
let bytes = 0x12345678901234567890123456789012u128.to_be_bytes();
assert_eq!(bytes, [0x12, 0x34, 0x56, 0x78, 0x90, 0x12, 0x34, 0x56, 0x78, 0x90, 0x12, 0x34, 0x56, 0x78, 0x90, 0x12]);
```

Source: [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs#L590).
