# `char`: `MIN` and `MAX`

## `MIN`

```rust
pub const MIN: char = '\0'
```

`impl char`. Stable since 1.83.0.

The lowest valid code point a `char` can have, `'\0'`.

Unlike integer types, `char` actually has a gap in the middle,
meaning that the range of possible `char`s is smaller than you
might expect. Ranges of `char` will automatically hop this gap
for you:

```rust
let dist = u32::from(char::MAX) - u32::from(char::MIN);
let size = (char::MIN..=char::MAX).count() as u32;
assert!(size < dist);
```

Despite this gap, the `MIN` and [`MAX`](#max) values can be used as bounds for
all `char` values.

### Examples

```rust
# fn something_which_returns_char() -> char { 'a' }
let c: char = something_which_returns_char();
assert!(char::MIN <= c);

let value_at_min = u32::from(char::MIN);
assert_eq!(char::from_u32(value_at_min), Some('\0'));
```

## `MAX`

```rust
pub const MAX: char = '\u{10FFFF}'
```

`impl char`. Stable since 1.52.0.

The highest valid code point a `char` can have, `'\u{10FFFF}'`.

Unlike integer types, `char` actually has a gap in the middle,
meaning that the range of possible `char`s is smaller than you
might expect. Ranges of `char` will automatically hop this gap
for you:

```rust
let dist = u32::from(char::MAX) - u32::from(char::MIN);
let size = (char::MIN..=char::MAX).count() as u32;
assert!(size < dist);
```

Despite this gap, the [`MIN`](#min) and `MAX` values can be used as bounds for
all `char` values.

### Examples

```rust
# fn something_which_returns_char() -> char { 'a' }
let c: char = something_which_returns_char();
assert!(c <= char::MAX);

let value_at_max = u32::from(char::MAX);
assert_eq!(char::from_u32(value_at_max), Some('\u{10FFFF}'));
assert_eq!(char::from_u32(value_at_max + 1), None);
```

Source: [`methods.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/char/methods.rs#L42).
