# Integer types: examples of `from_le` for `u8`, `u16`, `u32`, `u64`, `u128` and `usize`

## `from_le` for `u8`

```rust
let n = 0x1Au8;

if cfg!(target_endian = "little") {
    assert_eq!(u8::from_le(n), n)
} else {
    assert_eq!(u8::from_le(n), n.swap_bytes())
}
```

## `from_le` for `u16`

```rust
let n = 0x1Au16;

if cfg!(target_endian = "little") {
    assert_eq!(u16::from_le(n), n)
} else {
    assert_eq!(u16::from_le(n), n.swap_bytes())
}
```

## `from_le` for `u32`

```rust
let n = 0x1Au32;

if cfg!(target_endian = "little") {
    assert_eq!(u32::from_le(n), n)
} else {
    assert_eq!(u32::from_le(n), n.swap_bytes())
}
```

## `from_le` for `u64`

```rust
let n = 0x1Au64;

if cfg!(target_endian = "little") {
    assert_eq!(u64::from_le(n), n)
} else {
    assert_eq!(u64::from_le(n), n.swap_bytes())
}
```

## `from_le` for `u128`

```rust
let n = 0x1Au128;

if cfg!(target_endian = "little") {
    assert_eq!(u128::from_le(n), n)
} else {
    assert_eq!(u128::from_le(n), n.swap_bytes())
}
```

## `from_le` for `usize`

```rust
let n = 0x1Ausize;

if cfg!(target_endian = "little") {
    assert_eq!(usize::from_le(n), n)
} else {
    assert_eq!(usize::from_le(n), n.swap_bytes())
}
```

Source: [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs#L383).
