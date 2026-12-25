# `char`: `From<char>` for `u32`, `u64` and `u128`

## `From<char>` for `u32`

```rust
impl From<char> for u32 {
    fn from(c: char) -> Self;
}
```

Stable since 1.13.0; const is nightly-only: `const_convert`.

Converts a [`char`](../char-type.md) into a [`u32`](../../integer-types/unsigned-types.md).

### Examples

```rust
let c = 'c';
let u = u32::from(c);

assert!(4 == size_of_val(&u))
```

## `From<char>` for `u64`

```rust
impl From<char> for u64 {
    fn from(c: char) -> Self;
}
```

Stable since 1.51.0; const is nightly-only: `const_convert`.

Converts a [`char`](../char-type.md) into a [`u64`](../../integer-types/unsigned-types.md).

### Examples

```rust
let c = '👤';
let u = u64::from(c);

assert!(8 == size_of_val(&u))
```

## `From<char>` for `u128`

```rust
impl From<char> for u128 {
    fn from(c: char) -> Self;
}
```

Stable since 1.51.0; const is nightly-only: `const_convert`.

Converts a [`char`](../char-type.md) into a [`u128`](../../integer-types/unsigned-types.md).

### Examples

```rust
let c = '⚙';
let u = u128::from(c);

assert!(16 == size_of_val(&u))
```

Source: [`convert.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/char/convert.rs#L40).
