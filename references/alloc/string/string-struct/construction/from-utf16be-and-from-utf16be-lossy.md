# `String`: big-endian UTF-16 bytes with `from_utf16be` and `from_utf16be_lossy`

## `from_utf16be`

```rust
pub fn from_utf16be(v: &[u8]) -> Result<String, FromUtf16Error>
```

`impl String`. Stable since 1.98.0.

Decode a UTF-16BE–encoded vector `v` into a `String`,
returning [`Err`](../../../../core/result/result-enum/result-enum.md) if `v` contains any invalid data.

### Examples

Basic usage:

```rust
// 𝄞music
let v = &[0xD8, 0x34, 0xDD, 0x1E, 0x00, 0x6d, 0x00, 0x75,
          0x00, 0x73, 0x00, 0x69, 0x00, 0x63];
assert_eq!(String::from("𝄞music"),
           String::from_utf16be(v).unwrap());

// 𝄞mu<invalid>ic
let v = &[0xD8, 0x34, 0xDD, 0x1E, 0x00, 0x6d, 0x00, 0x75,
          0xD8, 0x00, 0x00, 0x69, 0x00, 0x63];
assert!(String::from_utf16be(v).is_err());
```

## `from_utf16be_lossy`

```rust
pub fn from_utf16be_lossy(v: &[u8]) -> String
```

`impl String`. Stable since 1.98.0.

Decode a UTF-16BE–encoded slice `v` into a `String`, replacing
invalid data with [the replacement character (`U+FFFD`)](../../../../core/primitive-types/char-type/utf8-and-utf16/replacement-character.md).

Unlike [`from_utf8_lossy`](from-utf8-lossy-and-from-utf8-lossy-owned.md#from_utf8_lossy) which returns a [`Cow<'a, str>`](../../../cow-enum/cow-enum.md),
`from_utf16le_lossy` returns a `String` since the UTF-16 to UTF-8
conversion requires a memory allocation.

### Examples

Basic usage:

```rust
// 𝄞mus<invalid>ic<invalid>
let v = &[0xD8, 0x34, 0xDD, 0x1E, 0x00, 0x6d, 0x00, 0x75,
          0x00, 0x73, 0xDD, 0x1E, 0x00, 0x69, 0x00, 0x63,
          0xD8, 0x34];

assert_eq!(String::from("𝄞mus\u{FFFD}ic\u{FFFD}"),
           String::from_utf16be_lossy(v));
```

Source: [`string.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/string.rs#L876).
