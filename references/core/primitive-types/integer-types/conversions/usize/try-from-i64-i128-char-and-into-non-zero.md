# `usize`: fallible `TryFrom` conversions from `i64`, `i128` and `char` and into `NonZero<usize>`

## `TryFrom<i64>` for `usize`

```rust
impl TryFrom<i64> for usize {
    fn try_from(u: i64) -> Result<Self, Self::Error>;
}
```

Stable since 1.34.0; const is nightly-only: `const_convert`.

[Error when the value is less than `usize::MIN`](try-from-u32-u64-u128-i8-i16-i32.md#tryfromi8-for-usize).

## `TryFrom<i128>` for `usize`

```rust
impl TryFrom<i128> for usize {
    fn try_from(u: i128) -> Result<Self, Self::Error>;
}
```

Stable since 1.34.0; const is nightly-only: `const_convert`.

[Error when the value is outside the range of the target type](../i8/try-from-i128-u8-u16-u32-u64.md#tryfromi128-for-i8).

## `TryFrom<usize>` for `NonZero<usize>`

```rust
impl TryFrom<usize> for NonZero<usize> {
    fn try_from(value: usize) -> Result<Self, Self::Error>;
}
```

Stable since 1.46.0; const is nightly-only: `const_convert`.

Attempts to convert [`usize`](../../unsigned-types.md) 
to [`NonZero<usize>`](../../../../num/non-zero-struct/non-zero-struct.md).

## `TryFrom<char>` for `usize`

```rust
impl TryFrom<char> for usize {
    fn try_from(c: char) -> Result<usize, Self::Error>;
}
```

Stable since 1.94.0; const is nightly-only: `const_convert`.

Maps a `char` with a code point from U+0000 to U+10FFFF (inclusive) to a `usize` in
`0x0000..=0x10FFFF` with the same value, failing if the final value is unrepresentable by
`usize`.

Generally speaking, this conversion can be seen as obtaining the character's corresponding
UTF-32 code point to the extent representable by pointer addresses.

### `try_from`

Tries to convert a [`char`](../../../char-type/char-type.md) into a [`usize`](../../unsigned-types.md).

#### Examples

```rust
let a = '\u{FFFF}'; // Always succeeds.
let b = '\u{10FFFF}'; // Conditionally succeeds.

assert_eq!(usize::try_from(a), Ok(0xFFFF));

if size_of::<usize>() >= size_of::<u32>() {
    assert_eq!(usize::try_from(b), Ok(0x10FFFF));
} else {
    assert!(matches!(usize::try_from(b), Err(_)));
}
```

Source: [`num.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/convert/num.rs#L573), [`convert.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/char/convert.rs).
