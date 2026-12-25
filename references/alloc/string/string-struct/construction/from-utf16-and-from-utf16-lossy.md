# `String`: native-endian UTF-16 with `from_utf16` and `from_utf16_lossy`

## `from_utf16`

```rust
pub fn from_utf16(v: &[u16]) -> Result<String, FromUtf16Error>
```

`impl String`. Stable since 1.0.0.

Decode a native endian UTF-16–encoded vector `v` into a `String`,
returning [`Err`](../../../../core/result/result-enum/result-enum.md) if `v` contains any invalid data.

### Examples

```rust
// 𝄞music
let v = &[0xD834, 0xDD1E, 0x006d, 0x0075,
          0x0073, 0x0069, 0x0063];
assert_eq!(String::from("𝄞music"),
           String::from_utf16(v).unwrap());

// 𝄞mu<invalid>ic
let v = &[0xD834, 0xDD1E, 0x006d, 0x0075,
          0xD800, 0x0069, 0x0063];
assert!(String::from_utf16(v).is_err());
```

## `from_utf16_lossy`

```rust
#[must_use]
pub fn from_utf16_lossy(v: &[u16]) -> String
```

`impl String`. Stable since 1.0.0.

Decode a native endian UTF-16–encoded slice `v` into a `String`,
replacing invalid data with [the replacement character (`U+FFFD`)](../../../../core/primitive-types/char-type/utf8-and-utf16/replacement-character.md).

Unlike [`from_utf8_lossy`](from-utf8-lossy-and-from-utf8-lossy-owned.md#from_utf8_lossy) which returns a [`Cow<'a, str>`](../../../cow-enum/cow-enum.md),
`from_utf16_lossy` returns a `String` since the UTF-16 to UTF-8
conversion requires a memory allocation.

### Examples

```rust
// 𝄞mus<invalid>ic<invalid>
let v = &[0xD834, 0xDD1E, 0x006d, 0x0075,
          0x0073, 0xDD1E, 0x0069, 0x0063,
          0xD834];

assert_eq!(String::from("𝄞mus\u{FFFD}ic\u{FFFD}"),
           String::from_utf16_lossy(v));
```

Source: [`string.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/string.rs#L723).
