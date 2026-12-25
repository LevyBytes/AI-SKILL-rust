# `array`: `Pattern` for `[char; N]` and `&[char; N]`

## `Pattern` for `[char; N]`

```rust
impl<const N: usize> Pattern for [char; N]
```

Nightly-only: `pattern`.

Searches for chars that are equal to any of the [`char`](../char-type/char-type.md)s in the array.

### Examples

```rust
assert_eq!("Hello world".find(['o', 'l']), Some(2));
assert_eq!("Hello world".find(['h', 'w']), Some(6));
```

## `Pattern` for `&'b [char; N]`

```rust
impl<'b, const N: usize> Pattern for &'b [char; N]
```

Nightly-only: `pattern`.

Searches for chars that are equal to any of the [`char`](../char-type/char-type.md)s in the array.

### Examples

```rust
assert_eq!("Hello world".find(&['o', 'l']), Some(2));
assert_eq!("Hello world".find(&['h', 'w']), Some(6));
```

Source: [`pattern.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/str/pattern.rs#L830).
