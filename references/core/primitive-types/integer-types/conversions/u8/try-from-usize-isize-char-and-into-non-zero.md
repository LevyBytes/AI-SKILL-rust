# `u8`: fallible `TryFrom` conversions from `usize`, `isize` and `char` and into `NonZero<u8>`

## `TryFrom<usize>` for `u8`

```rust
impl TryFrom<usize> for u8 {
    fn try_from(u: usize) -> Result<Self, Self::Error>;
}
```

Stable since 1.34.0; const is nightly-only: `const_convert`.

[Error when the value is greater than `u8::MAX`](../u128/try-into-bool-u8-u16-u32-u64.md#tryfromu128-for-u8).

## `TryFrom<isize>` for `u8`

```rust
impl TryFrom<isize> for u8 {
    fn try_from(u: isize) -> Result<Self, Self::Error>;
}
```

Stable since 1.34.0; const is nightly-only: `const_convert`.

[Error when the value is outside the range of the target type](../i8/try-from-i128-u8-u16-u32-u64.md#tryfromi128-for-i8).

## `TryFrom<u8>` for `NonZero<u8>`

```rust
impl TryFrom<u8> for NonZero<u8> {
    fn try_from(value: u8) -> Result<Self, Self::Error>;
}
```

Stable since 1.46.0; const is nightly-only: `const_convert`.

Attempts to convert [`u8`](../../unsigned-types.md) 
to [`NonZero<u8>`](../../../../num/non-zero-struct/non-zero-struct.md).

## `TryFrom<char>` for `u8`

```rust
impl TryFrom<char> for u8 {
    fn try_from(c: char) -> Result<u8, Self::Error>;
}
```

Stable since 1.59.0; const is nightly-only: `const_convert`.

Maps a `char` with a code point from U+0000 to U+00FF (inclusive) to a byte in `0x00..=0xFF` with
the same value, failing if the code point is greater than U+00FF.

See [`impl From<u8> for char`](../../../char-type/char-type.md) for details on the encoding.

### `try_from`

Tries to convert a [`char`](../../../char-type/char-type.md) into a [`u8`](../../unsigned-types.md).

#### Examples

```rust
let a = 'ÿ'; // U+00FF
let b = 'Ā'; // U+0100

assert_eq!(u8::try_from(a), Ok(0xFF_u8));
assert!(u8::try_from(b).is_err());
```

Source: [`num.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/convert/num.rs#L561), [`convert.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/char/convert.rs).
