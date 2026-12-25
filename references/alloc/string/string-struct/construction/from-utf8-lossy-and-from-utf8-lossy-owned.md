# `String`: tolerant decoding with `from_utf8_lossy` and `from_utf8_lossy_owned`

## `from_utf8_lossy`

```rust
#[must_use]
pub fn from_utf8_lossy(v: &[u8]) -> Cow<'_, str>
```

`impl String`. Stable since 1.0.0.

Converts a slice of bytes to a string, including invalid characters.

Strings are made of bytes ([`u8`](../../../../core/primitive-types/integer-types/unsigned-types.md)), and a slice of bytes
([`&[u8]`](../../../../core/primitive-types/slice-type/slice-type.md)) is made of bytes, so this function converts
between the two. Not all byte slices are valid strings, however: strings
are required to be valid UTF-8. During this conversion,
`from_utf8_lossy()` will replace any invalid UTF-8 sequences with
[`U+FFFD REPLACEMENT CHARACTER`](../../../../core/primitive-types/char-type/utf8-and-utf16/replacement-character.md), which looks like this: �

If you are sure that the byte slice is valid UTF-8, and you don't want
to incur the overhead of the conversion, there is an unsafe version
of this function, [`from_utf8_unchecked`](from-utf8-and-from-utf8-unchecked.md#from_utf8_unchecked), which has the same behavior
but skips the checks.

This function returns a [`Cow<'a, str>`](../../../cow-enum/cow-enum.md). If our byte slice is invalid
UTF-8, then we need to insert the replacement characters, which will
change the size of the string, and hence, require a `String`. But if
it's already valid UTF-8, we don't need a new allocation. This return
type allows us to handle both cases.

### Examples

Basic usage:

```rust
// some bytes, in a vector
let sparkle_heart = vec![240, 159, 146, 150];

let sparkle_heart = String::from_utf8_lossy(&sparkle_heart);

assert_eq!("💖", sparkle_heart);
```

Incorrect bytes:

```rust
// some invalid bytes
let input = b"Hello \xF0\x90\x80World";
let output = String::from_utf8_lossy(input);

assert_eq!("Hello �World", output);
```

## `from_utf8_lossy_owned`

```rust
#[must_use]
pub fn from_utf8_lossy_owned(v: Vec<u8>) -> String
```

`impl String`. Stable since 1.99.0.

Converts a [`Vec<u8>`](../../../vec/vec-struct/vec-struct.md) to a `String`, substituting invalid UTF-8
sequences with replacement characters.

See [`from_utf8_lossy`](#from_utf8_lossy) for more details.

Note that this function does not guarantee reuse of the original `Vec`
allocation.

### Examples

Basic usage:

```rust
// some bytes, in a vector
let sparkle_heart = vec![240, 159, 146, 150];

let sparkle_heart = String::from_utf8_lossy_owned(sparkle_heart);

assert_eq!(String::from("💖"), sparkle_heart);
```

Incorrect bytes:

```rust
// some invalid bytes
let input: Vec<u8> = b"Hello \xF0\x90\x80World".into();
let output = String::from_utf8_lossy_owned(input);

assert_eq!(String::from("Hello �World"), output);
```

Source: [`string.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/string.rs#L628).
