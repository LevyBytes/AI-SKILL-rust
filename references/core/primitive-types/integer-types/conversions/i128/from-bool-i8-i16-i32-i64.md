# `i128`: lossless `From` conversions from `bool` and the signed types `i8` through `i64`

## `From<bool>` for `i128`

```rust
impl From<bool> for i128 {
    fn from(b: bool) -> Self;
}
```

Stable since 1.28.0; const is nightly-only: `const_convert`.

Converts from [`bool`](../../../bool-type/bool-type.md) to
[`i128`](../../c-abi-compatibility.md)
, by turning `false` into `0` and `true` into `1`.

### Examples

```rust
assert_eq!(i128::from(false), 0);

assert_eq!(i128::from(true), 1);
```

## `From<i8>` for `i128`

```rust
impl From<i8> for i128 {
    fn from(small: i8) -> Self;
}
```

Stable since 1.26.0; const is nightly-only: `const_convert`.

Converts from [`i8`](../../signed-types.md) to [`i128`](../../c-abi-compatibility.md) losslessly.

## `From<i16>` for `i128`

```rust
impl From<i16> for i128 {
    fn from(small: i16) -> Self;
}
```

Stable since 1.26.0; const is nightly-only: `const_convert`.

Converts from [`i16`](../../signed-types.md) to [`i128`](../../c-abi-compatibility.md) losslessly.

## `From<i32>` for `i128`

```rust
impl From<i32> for i128 {
    fn from(small: i32) -> Self;
}
```

Stable since 1.26.0; const is nightly-only: `const_convert`.

Converts from [`i32`](../../signed-types.md) to [`i128`](../../c-abi-compatibility.md) losslessly.

## `From<i64>` for `i128`

```rust
impl From<i64> for i128 {
    fn from(small: i64) -> Self;
}
```

Stable since 1.26.0; const is nightly-only: `const_convert`.

Converts from [`i64`](../../signed-types.md) to [`i128`](../../c-abi-compatibility.md) losslessly.

Source: [`num.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/convert/num.rs#L141).
