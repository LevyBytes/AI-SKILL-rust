# `str`: `is_ascii`, `as_ascii` and `as_ascii_unchecked`

## `is_ascii`

```rust
#[must_use]
pub const fn is_ascii(&self) -> bool
```

`impl str`. Stable since 1.23.0; const since 1.74.0.

Checks if all characters in this string are within the ASCII range.

An empty string returns `true`.

### Examples

```rust
let ascii = "hello!\n";
let non_ascii = "Grüße, Jürgen ❤";

assert!(ascii.is_ascii());
assert!(!non_ascii.is_ascii());
```

## `as_ascii`

```rust
#[must_use]
pub const fn as_ascii(&self) -> Option<&[Char]>
```

`impl str`. Nightly-only: `ascii_char`.

If this string slice [`is_ascii`](#is_ascii), returns it as a slice
of [ASCII characters](../../../ascii-char-enum/char-enum.md), otherwise returns `None`.

## `as_ascii_unchecked`

```rust
#[must_use]
pub const unsafe fn as_ascii_unchecked(&self) -> &[Char]
```

`impl str`. Nightly-only: `ascii_char`.

Converts this string slice into a slice of [ASCII characters](../../../ascii-char-enum/char-enum.md),
without checking whether they are valid.

### Safety

Every character in this string must be ASCII, or else this is UB.

Source: [`str`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/str/mod.rs#L2797).
