# `bool`: `From<bool>` for `u128`, `usize`, `i8` and `i16`

## `From<bool>` for `u128`

```rust
impl From<bool> for u128 {
    fn from(b: bool) -> Self;
}
```

Stable since 1.28.0; const is nightly-only: `const_convert`.

Converts from [`bool`](bool-type.md) to
[`u128`](../integer-types/unsigned-types.md)
, by turning `false` into `0` and `true` into `1`.

### Examples

```rust
assert_eq!(u128::from(false), 0);

assert_eq!(u128::from(true), 1);
```

## `From<bool>` for `usize`

```rust
impl From<bool> for usize {
    fn from(b: bool) -> Self;
}
```

Stable since 1.28.0; const is nightly-only: `const_convert`.

Converts from [`bool`](bool-type.md) to
[`usize`](../integer-types/unsigned-types.md)
, by turning `false` into `0` and `true` into `1`.

### Examples

```rust
assert_eq!(usize::from(false), 0);

assert_eq!(usize::from(true), 1);
```

## `From<bool>` for `i8`

```rust
impl From<bool> for i8 {
    fn from(b: bool) -> Self;
}
```

Stable since 1.28.0; const is nightly-only: `const_convert`.

Converts from [`bool`](bool-type.md) to
[`i8`](../integer-types/signed-types.md)
, by turning `false` into `0` and `true` into `1`.

### Examples

```rust
assert_eq!(i8::from(false), 0);

assert_eq!(i8::from(true), 1);
```

## `From<bool>` for `i16`

```rust
impl From<bool> for i16 {
    fn from(b: bool) -> Self;
}
```

Stable since 1.28.0; const is nightly-only: `const_convert`.

Converts from [`bool`](bool-type.md) to
[`i16`](../integer-types/signed-types.md)
, by turning `false` into `0` and `true` into `1`.

### Examples

```rust
assert_eq!(i16::from(false), 0);

assert_eq!(i16::from(true), 1);
```

Source: [`num.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/convert/num.rs#L140).
