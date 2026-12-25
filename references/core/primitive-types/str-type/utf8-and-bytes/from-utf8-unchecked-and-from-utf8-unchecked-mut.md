# `str`: `from_utf8_unchecked` and `from_utf8_unchecked_mut`

## `from_utf8_unchecked`

```rust
#[must_use]
pub const unsafe fn from_utf8_unchecked(v: &[u8]) -> &str
```

`impl str`. Stable since 1.87.0; const since 1.87.0.

Converts a slice of bytes to a string slice without checking
that the string contains valid UTF-8.

See the safe version, [`from_utf8`](../../../str/from-utf8-function.md), for more information.

### Safety

The bytes passed in must be valid UTF-8.

### Examples

Basic usage:

```rust
// some bytes, in a vector
let sparkle_heart = vec![240, 159, 146, 150];

let sparkle_heart = unsafe {
    str::from_utf8_unchecked(&sparkle_heart)
};

assert_eq!("💖", sparkle_heart);
```

## `from_utf8_unchecked_mut`

```rust
#[must_use]
pub const unsafe fn from_utf8_unchecked_mut(v: &mut [u8]) -> &mut str
```

`impl str`. Stable since 1.87.0; const since 1.87.0.

Converts a slice of bytes to a string slice without checking
that the string contains valid UTF-8; mutable version.

See the immutable version, [`from_utf8_unchecked()`](../../../str/from-utf8-unchecked-and-unchecked-mut-functions.md#from_utf8_unchecked) for documentation and safety requirements.

### Examples

Basic usage:

```rust
let mut heart = vec![240, 159, 146, 150];
let heart = unsafe { str::from_utf8_unchecked_mut(&mut heart) };

assert_eq!("💖", heart);
```

Source: [`str`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/str/mod.rs#L318).
