# `bool`: `From<bool>` for `u8`, `u16`, `u32` and `u64`

## `From<bool>` for `u8`

```rust
impl From<bool> for u8 {
    fn from(b: bool) -> Self;
}
```

Stable since 1.28.0; const is nightly-only: `const_convert`.

Converts from [`bool`](bool-type.md) to
[`u8`](../integer-types/unsigned-types.md)
, by turning `false` into `0` and `true` into `1`.

### Examples

```rust
assert_eq!(u8::from(false), 0);

assert_eq!(u8::from(true), 1);
```

## `From<bool>` for `u16`

```rust
impl From<bool> for u16 {
    fn from(b: bool) -> Self;
}
```

Stable since 1.28.0; const is nightly-only: `const_convert`.

Converts from [`bool`](bool-type.md) to
[`u16`](../integer-types/unsigned-types.md)
, by turning `false` into `0` and `true` into `1`.

### Examples

```rust
assert_eq!(u16::from(false), 0);

assert_eq!(u16::from(true), 1);
```

## `From<bool>` for `u32`

```rust
impl From<bool> for u32 {
    fn from(b: bool) -> Self;
}
```

Stable since 1.28.0; const is nightly-only: `const_convert`.

Converts from [`bool`](bool-type.md) to
[`u32`](../integer-types/unsigned-types.md)
, by turning `false` into `0` and `true` into `1`.

### Examples

```rust
assert_eq!(u32::from(false), 0);

assert_eq!(u32::from(true), 1);
```

## `From<bool>` for `u64`

```rust
impl From<bool> for u64 {
    fn from(b: bool) -> Self;
}
```

Stable since 1.28.0; const is nightly-only: `const_convert`.

Converts from [`bool`](bool-type.md) to
[`u64`](../integer-types/unsigned-types.md)
, by turning `false` into `0` and `true` into `1`.

### Examples

```rust
assert_eq!(u64::from(false), 0);

assert_eq!(u64::from(true), 1);
```

Source: [`num.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/convert/num.rs#L140).
