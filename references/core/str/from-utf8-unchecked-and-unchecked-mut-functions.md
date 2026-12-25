# `std::str::from_utf8_unchecked` and `from_utf8_unchecked_mut` functions

## `from_utf8_unchecked`

```rust
#[must_use]
pub const unsafe fn from_utf8_unchecked(v: &[u8]) -> &str
```

`std::str::from_utf8_unchecked`, also `core::str::from_utf8_unchecked`. Stable since 1.0.0; const since 1.55.0.

Converts a slice of bytes to a string slice without checking
that the string contains valid UTF-8.

This is an alias to [`str::from_utf8_unchecked`](../primitive-types/str-type/utf8-and-bytes/from-utf8-unchecked-and-from-utf8-unchecked-mut.md#from_utf8_unchecked).

See the safe version, [`from_utf8`](from-utf8-function.md), for more information.

### Safety

The bytes passed in must be valid UTF-8.

### Examples

Basic usage:

```rust
use std::str;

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

`std::str::from_utf8_unchecked_mut`, also `core::str::from_utf8_unchecked_mut`. Stable since 1.20.0; const since 1.83.0.

Converts a slice of bytes to a string slice without checking
that the string contains valid UTF-8; mutable version.

This is an alias to [`str::from_utf8_unchecked_mut`](../primitive-types/str-type/utf8-and-bytes/from-utf8-unchecked-and-from-utf8-unchecked-mut.md#from_utf8_unchecked_mut).

See the immutable version, [`from_utf8_unchecked()`](#from_utf8_unchecked) for documentation and safety requirements.

### Examples

Basic usage:

```rust
use std::str;

let mut heart = vec![240, 159, 146, 150];
let heart = unsafe { str::from_utf8_unchecked_mut(&mut heart) };

assert_eq!("💖", heart);
```

Source: [`converts.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/str/converts.rs#L178).
