# Integer types: examples of `from_le` for `i8`, `i16`, `i32`, `i128` and `isize`

## `from_le` for `i8`

```rust
let n = 0x1Ai8;

if cfg!(target_endian = "little") {
    assert_eq!(i8::from_le(n), n)
} else {
    assert_eq!(i8::from_le(n), n.swap_bytes())
}
```

## `from_le` for `i16`

```rust
let n = 0x1Ai16;

if cfg!(target_endian = "little") {
    assert_eq!(i16::from_le(n), n)
} else {
    assert_eq!(i16::from_le(n), n.swap_bytes())
}
```

## `from_le` for `i32`

```rust
let n = 0x1Ai32;

if cfg!(target_endian = "little") {
    assert_eq!(i32::from_le(n), n)
} else {
    assert_eq!(i32::from_le(n), n.swap_bytes())
}
```

## `from_le` for `i128`

```rust
let n = 0x1Ai128;

if cfg!(target_endian = "little") {
    assert_eq!(i128::from_le(n), n)
} else {
    assert_eq!(i128::from_le(n), n.swap_bytes())
}
```

## `from_le` for `isize`

```rust
let n = 0x1Aisize;

if cfg!(target_endian = "little") {
    assert_eq!(isize::from_le(n), n)
} else {
    assert_eq!(isize::from_le(n), n.swap_bytes())
}
```

Source: [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs#L383).
