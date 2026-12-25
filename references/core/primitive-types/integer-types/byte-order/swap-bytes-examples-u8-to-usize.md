# Integer types: examples of `swap_bytes` for `u8`, `u16`, `u32`, `u64`, `u128` and `usize`

## Examples for `u8`

```rust
let n = 0x12u8;
let m = n.swap_bytes();

assert_eq!(m, 0x12);
```

## Examples for `u16`

```rust
let n = 0x1234u16;
let m = n.swap_bytes();

assert_eq!(m, 0x3412);
```

## Examples for `u32`

```rust
let n = 0x12345678u32;
let m = n.swap_bytes();

assert_eq!(m, 0x78563412);
```

## Examples for `u64` and `usize`

```rust
let n = 0x1234567890123456u64;
let m = n.swap_bytes();

assert_eq!(m, 0x5634129078563412);
```

## Examples for `u128`

```rust
let n = 0x12345678901234567890123456789012u128;
let m = n.swap_bytes();

assert_eq!(m, 0x12907856341290785634129078563412);
```

Source: [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs#L383).
