# Integer types: examples of `to_le_bytes` for `i8`, `i16`, `i32` and `i128`

## `to_le_bytes` for `i8`

```rust
let bytes = 0x12i8.to_le_bytes();
assert_eq!(bytes, [0x12]);
```

## `to_le_bytes` for `i16`

```rust
let bytes = 0x1234i16.to_le_bytes();
assert_eq!(bytes, [0x34, 0x12]);
```

## `to_le_bytes` for `i32`

```rust
let bytes = 0x12345678i32.to_le_bytes();
assert_eq!(bytes, [0x78, 0x56, 0x34, 0x12]);
```

## `to_le_bytes` for `i128`

```rust
let bytes = 0x12345678901234567890123456789012i128.to_le_bytes();
assert_eq!(bytes, [0x12, 0x90, 0x78, 0x56, 0x34, 0x12, 0x90, 0x78, 0x56, 0x34, 0x12, 0x90, 0x78, 0x56, 0x34, 0x12]);
```

Source: [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs#L383).
