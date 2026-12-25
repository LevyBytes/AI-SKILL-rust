# `str`: `is_char_boundary`, `floor_char_boundary` and `ceil_char_boundary`

## `is_char_boundary`

```rust
#[must_use]
pub const fn is_char_boundary(&self, index: usize) -> bool
```

`impl str`. Stable since 1.9.0; const since 1.86.0.

Checks that `index`-th byte is the first byte in a UTF-8 code point
sequence or the end of the string.

The start and end of the string (when `index == self.len()`) are
considered to be boundaries.

Returns `false` if `index` is greater than `self.len()`.

### Examples

```rust
let s = "Löwe 老虎 Léopard";
assert!(s.is_char_boundary(0));
// start of `老`
assert!(s.is_char_boundary(6));
assert!(s.is_char_boundary(s.len()));

// second byte of `ö`
assert!(!s.is_char_boundary(2));

// third byte of `老`
assert!(!s.is_char_boundary(8));
```

## `floor_char_boundary`

```rust
pub const fn floor_char_boundary(&self, index: usize) -> usize
```

`impl str`. Stable since 1.91.0; const since 1.91.0.

Finds the closest `x` not exceeding `index` where [`is_char_boundary(x)`](#is_char_boundary) is `true`.

This method can help you truncate a string so that it's still valid UTF-8, but doesn't
exceed a given number of bytes. Note that this is done purely at the character level
and can still visually split graphemes, even though the underlying characters aren't
split. For example, the emoji 🧑‍🔬 (scientist) could be split so that the string only
includes 🧑 (person) instead.

### Examples

```rust
let s = "❤️🧡💛💚💙💜";
assert_eq!(s.len(), 26);
assert!(!s.is_char_boundary(13));

let closest = s.floor_char_boundary(13);
assert_eq!(closest, 10);
assert_eq!(&s[..closest], "❤️🧡");
```

## `ceil_char_boundary`

```rust
pub const fn ceil_char_boundary(&self, index: usize) -> usize
```

`impl str`. Stable since 1.91.0; const since 1.91.0.

Finds the closest `x` not below `index` where [`is_char_boundary(x)`](#is_char_boundary) is `true`.

If `index` is greater than the length of the string, this returns the length of the string.

This method is the natural complement to [`floor_char_boundary`](#floor_char_boundary). See that method
for more details.

### Examples

```rust
let s = "❤️🧡💛💚💙💜";
assert_eq!(s.len(), 26);
assert!(!s.is_char_boundary(13));

let closest = s.ceil_char_boundary(13);
assert_eq!(closest, 14);
assert_eq!(&s[..closest], "❤️🧡💛");
```

Source: [`str`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/str/mod.rs#L375).
