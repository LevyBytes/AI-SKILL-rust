# `std::char::ToUppercase`, `ToTitlecase` and `ToLowercase` structs

## `ToUppercase` struct

```rust
pub struct ToUppercase(/* private fields */);
```

`std::char::ToUppercase`, also `core::char::ToUppercase`. Stable since 1.0.0.

Returns an iterator that yields the uppercase equivalent of a `char`.

This `struct` is created by the [`to_uppercase`](../primitive-types/char-type/letter-case/to-uppercase.md) method on [`char`](../primitive-types/char-type/char-type.md). See
its documentation for more.

### Trait implementations

```rust
impl Debug for ToUppercase
impl Clone for ToUppercase
impl Iterator for ToUppercase
impl DoubleEndedIterator for ToUppercase
impl FusedIterator for ToUppercase
impl ExactSizeIterator for ToUppercase
impl TrustedLen for ToUppercase
impl Display for ToUppercase
```

## `ToTitlecase` struct

```rust
pub struct ToTitlecase(/* private fields */);
```

`std::char::ToTitlecase`, also `core::char::ToTitlecase`. Nightly-only: `titlecase`.

Returns an iterator that yields the titlecase equivalent of a `char`.

This `struct` is created by the [`to_titlecase`](../primitive-types/char-type/letter-case/to-titlecase.md) method on [`char`](../primitive-types/char-type/char-type.md). See
its documentation for more.

### Trait implementations

```rust
impl Debug for ToTitlecase
impl Clone for ToTitlecase
impl Iterator for ToTitlecase
impl DoubleEndedIterator for ToTitlecase
impl FusedIterator for ToTitlecase
impl ExactSizeIterator for ToTitlecase
impl TrustedLen for ToTitlecase
impl Display for ToTitlecase
```

## `ToLowercase` struct

```rust
pub struct ToLowercase(/* private fields */);
```

`std::char::ToLowercase`, also `core::char::ToLowercase`. Stable since 1.0.0.

Returns an iterator that yields the lowercase equivalent of a `char`.

This `struct` is created by the [`to_lowercase`](../primitive-types/char-type/letter-case/to-lowercase.md) method on [`char`](../primitive-types/char-type/char-type.md). See
its documentation for more.

### Trait implementations

```rust
impl Debug for ToLowercase
impl Clone for ToLowercase
impl Iterator for ToLowercase
impl DoubleEndedIterator for ToLowercase
impl FusedIterator for ToLowercase
impl ExactSizeIterator for ToLowercase
impl TrustedLen for ToLowercase
impl Display for ToLowercase
```

Source: [`char`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/char/mod.rs#L477).
