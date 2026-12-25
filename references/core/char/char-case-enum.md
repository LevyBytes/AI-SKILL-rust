# `std::char::CharCase` enum

```rust
pub enum CharCase {
    Lower = 0b00,
    Title = 0b10,
    Upper = 0b11,
}
```

`std::char::CharCase`, also `core::char::CharCase`. Nightly-only: `titlecase`.

The case of a cased character,
as returned by [`char::case`](../primitive-types/char-type/letter-case/is-cased-is-titlecase-and-case.md#case).

Titlecase characters conceptually are composed of an uppercase portion
followed by a lowercase portion.
The variant discriminants represent this:
the most significant bit represents whether the case
conceptually starts as uppercase, while the least significant bit
represents whether it conceptually ends as uppercase.

## Variants

- **`Lower`**: Lowercase. Corresponds to the `Lowercase` Unicode property.
- **`Title`**: Titlecase. Corresponds to the `Titlecase_Letter` Unicode general category.
- **`Upper`**: Uppercase. Corresponds to the `Uppercase` Unicode property.

## Trait implementations

```rust
impl Clone for CharCase
impl Copy for CharCase
impl Debug for CharCase
impl StructuralPartialEq for CharCase
impl PartialEq for CharCase
impl Eq for CharCase
impl Hash for CharCase
impl PartialOrd for CharCase
impl Ord for CharCase
```

Source: [`char`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/char/mod.rs#L669).
