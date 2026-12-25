# `char`: `len_utf8` and `len_utf16`

## `len_utf8`

```rust
#[must_use]
pub const fn len_utf8(self) -> usize
```

`impl char`. Stable since 1.0.0; const since 1.52.0.

Returns the number of bytes this `char` would need if encoded in UTF-8.

That number of bytes is always between 1 and 4, inclusive.

### Examples

Basic usage:

```rust
let len = 'A'.len_utf8();
assert_eq!(len, 1);

let len = 'ß'.len_utf8();
assert_eq!(len, 2);

let len = 'ℝ'.len_utf8();
assert_eq!(len, 3);

let len = '💣'.len_utf8();
assert_eq!(len, 4);
```

The `&str` type guarantees that its contents are UTF-8, and so we can compare the length it
would take if each code point was represented as a `char` vs in the `&str` itself:

```rust
// as chars
let eastern = '東';
let capital = '京';

// both can be represented as three bytes
assert_eq!(3, eastern.len_utf8());
assert_eq!(3, capital.len_utf8());

// as a &str, these two are encoded in UTF-8
let tokyo = "東京";

let len = eastern.len_utf8() + capital.len_utf8();

// we can see that they take six bytes total...
assert_eq!(6, tokyo.len());

// ... just like the &str
assert_eq!(len, tokyo.len());
```

## `len_utf16`

```rust
#[must_use]
pub const fn len_utf16(self) -> usize
```

`impl char`. Stable since 1.0.0; const since 1.52.0.

Returns the number of 16-bit code units this `char` would need if
encoded in UTF-16.

That number of code units is always either 1 or 2, for unicode scalar values in
the [basic multilingual plane](http://www.unicode.org/glossary/#basic_multilingual_plane) or [supplementary planes](http://www.unicode.org/glossary/#supplementary_planes) respectively.

See the documentation for [`len_utf8()`](#len_utf8) for more explanation of this
concept. This function is a mirror, but for UTF-16 instead of UTF-8.

### Examples

Basic usage:

```rust
let n = 'ß'.len_utf16();
assert_eq!(n, 1);

let len = '💣'.len_utf16();
assert_eq!(len, 2);
```

Source: [`methods.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/char/methods.rs#L665).
