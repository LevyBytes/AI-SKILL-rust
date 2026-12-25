# `char`: `encode_utf8` and `encode_utf16`

## `encode_utf8`

```rust
pub const fn encode_utf8(self, dst: &mut [u8]) -> &mut str
```

`impl char`. Stable since 1.15.0; const since 1.83.0.

Encodes this character as UTF-8 into the provided byte buffer,
and then returns the subslice of the buffer that contains the encoded character.

### Panics

Panics if the buffer is not large enough.
A buffer of length four is large enough to encode any `char`.

### Examples

In both of these examples, 'ß' takes two bytes to encode.

```rust
let mut b = [0; 2];

let result = 'ß'.encode_utf8(&mut b);

assert_eq!(result, "ß");

assert_eq!(result.len(), 2);
```

A buffer that's too small:

```rust,should_panic
let mut b = [0; 1];

// this panics
'ß'.encode_utf8(&mut b);
```

## `encode_utf16`

```rust
pub const fn encode_utf16(self, dst: &mut [u16]) -> &mut [u16]
```

`impl char`. Stable since 1.15.0; const since 1.84.0.

Encodes this character as native endian UTF-16 into the provided `u16` buffer,
and then returns the subslice of the buffer that contains the encoded character.

### Panics

Panics if the buffer is not large enough.
A buffer of length 2 is large enough to encode any `char`.

### Examples

In both of these examples, '𝕊' takes two `u16`s to encode.

```rust
let mut b = [0; 2];

let result = '𝕊'.encode_utf16(&mut b);

assert_eq!(result.len(), 2);
```

A buffer that's too small:

```rust,should_panic
let mut b = [0; 1];

// this panics
'𝕊'.encode_utf16(&mut b);
```

Source: [`methods.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/char/methods.rs#L734).
