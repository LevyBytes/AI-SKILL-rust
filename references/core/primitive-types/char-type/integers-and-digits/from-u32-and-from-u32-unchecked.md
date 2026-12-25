# `char`: `from_u32` and `from_u32_unchecked`

## `from_u32`

```rust
#[must_use]
pub const fn from_u32(i: u32) -> Option<char>
```

`impl char`. Stable since 1.52.0; const since 1.67.0.

Converts a `u32` to a `char`.

Note that all `char`s are valid [`u32`](../../integer-types/unsigned-types.md)s, and can be cast to one with
[`as`](../../../../std/keywords/as-keyword.md):

```rust
let c = '💯';
let i = c as u32;

assert_eq!(128175, i);
```

However, the reverse is not true: not all valid [`u32`](../../integer-types/unsigned-types.md)s are valid
`char`s. `from_u32()` will return `None` if the input is not a valid value
for a `char`.

For an unsafe version of this function which ignores these checks, see
[`from_u32_unchecked`](#from_u32_unchecked).

### Examples

Basic usage:

```rust
let c = char::from_u32(0x2764);

assert_eq!(Some('❤'), c);
```

Returning `None` when the input is not a valid `char`:

```rust
let c = char::from_u32(0x110000);

assert_eq!(None, c);
```

## `from_u32_unchecked`

```rust
#[must_use]
pub const unsafe fn from_u32_unchecked(i: u32) -> char
```

`impl char`. Stable since 1.52.0; const since 1.81.0.

Converts a `u32` to a `char`, ignoring validity.

Note that all `char`s are valid [`u32`](../../integer-types/unsigned-types.md)s, and can be cast to one with
`as`:

```rust
let c = '💯';
let i = c as u32;

assert_eq!(128175, i);
```

However, the reverse is not true: not all valid [`u32`](../../integer-types/unsigned-types.md)s are valid
`char`s. `from_u32_unchecked()` will ignore this, and blindly cast to
`char`, possibly creating an invalid one.

### Safety

This function is unsafe, as it may construct invalid `char` values.

For a safe version of this function, see the [`from_u32`](#from_u32) function.

### Examples

Basic usage:

```rust
let c = unsafe { char::from_u32_unchecked(0x2764) };

assert_eq!('❤', c);
```

Source: [`methods.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/char/methods.rs#L202).
