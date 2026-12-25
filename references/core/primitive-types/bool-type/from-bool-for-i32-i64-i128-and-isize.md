# `bool`: `From<bool>` for `i32`, `i64`, `i128` and `isize`

## `From<bool>` for `i32`

```rust
impl From<bool> for i32 {
    fn from(b: bool) -> Self;
}
```

Stable since 1.28.0; const is nightly-only: `const_convert`.

Converts from [`bool`](bool-type.md) to
[`i32`](../integer-types/signed-types.md)
, by turning `false` into `0` and `true` into `1`.

### Examples

```rust
assert_eq!(i32::from(false), 0);

assert_eq!(i32::from(true), 1);
```

## `From<bool>` for `i64`

```rust
impl From<bool> for i64 {
    fn from(b: bool) -> Self;
}
```

Stable since 1.28.0; const is nightly-only: `const_convert`.

Converts from [`bool`](bool-type.md) to
[`i64`](../integer-types/signed-types.md)
, by turning `false` into `0` and `true` into `1`.

### Examples

```rust
assert_eq!(i64::from(false), 0);

assert_eq!(i64::from(true), 1);
```

## `From<bool>` for `i128`

```rust
impl From<bool> for i128 {
    fn from(b: bool) -> Self;
}
```

Stable since 1.28.0; const is nightly-only: `const_convert`.

Converts from [`bool`](bool-type.md) to
[`i128`](../integer-types/c-abi-compatibility.md)
, by turning `false` into `0` and `true` into `1`.

### Examples

```rust
assert_eq!(i128::from(false), 0);

assert_eq!(i128::from(true), 1);
```

## `From<bool>` for `isize`

```rust
impl From<bool> for isize {
    fn from(b: bool) -> Self;
}
```

Stable since 1.28.0; const is nightly-only: `const_convert`.

Converts from [`bool`](bool-type.md) to
[`isize`](../integer-types/signed-types.md)
, by turning `false` into `0` and `true` into `1`.

### Examples

```rust
assert_eq!(isize::from(false), 0);

assert_eq!(isize::from(true), 1);
```

Source: [`num.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/convert/num.rs#L141).
