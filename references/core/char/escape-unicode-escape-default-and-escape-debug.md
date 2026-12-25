# `std::char::EscapeUnicode`, `EscapeDefault` and `EscapeDebug` structs

## `EscapeUnicode` struct

```rust
pub struct EscapeUnicode(/* private fields */);
```

`std::char::EscapeUnicode`, also `core::char::EscapeUnicode`. Stable since 1.0.0.

Returns an iterator that yields the hexadecimal Unicode escape of a
character, as `char`s.

This `struct` is created by the [`escape_unicode`](../primitive-types/char-type/escaping/escape-unicode.md) method on [`char`](../primitive-types/char-type/char-type.md). See
its documentation for more.

### Trait implementations

```rust
impl Clone for EscapeUnicode
impl Debug for EscapeUnicode
impl Iterator for EscapeUnicode
impl ExactSizeIterator for EscapeUnicode
impl FusedIterator for EscapeUnicode
impl Display for EscapeUnicode
```

## `EscapeDefault` struct

```rust
pub struct EscapeDefault(/* private fields */);
```

`std::char::EscapeDefault`, also `core::char::EscapeDefault`. Stable since 1.0.0.

An iterator that yields the literal escape code of a `char`.

This `struct` is created by the [`escape_default`](../primitive-types/char-type/escaping/escape-default.md) method on [`char`](../primitive-types/char-type/char-type.md). See
its documentation for more.

### Trait implementations

```rust
impl Clone for EscapeDefault
impl Debug for EscapeDefault
impl Iterator for EscapeDefault
impl ExactSizeIterator for EscapeDefault
impl FusedIterator for EscapeDefault
impl Display for EscapeDefault
```

## `EscapeDebug` struct

```rust
pub struct EscapeDebug(/* private fields */);
```

`std::char::EscapeDebug`, also `core::char::EscapeDebug`. Stable since 1.20.0.

An iterator that yields the literal escape code of a `char`.

This `struct` is created by the [`escape_debug`](../primitive-types/char-type/escaping/escape-debug.md) method on [`char`](../primitive-types/char-type/char-type.md). See its
documentation for more.

### Trait implementations

```rust
impl Clone for EscapeDebug
impl Debug for EscapeDebug
impl Iterator for EscapeDebug
impl ExactSizeIterator for EscapeDebug
impl FusedIterator for EscapeDebug
impl Display for EscapeDebug
```

Source: [`char`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/char/mod.rs#L167).
