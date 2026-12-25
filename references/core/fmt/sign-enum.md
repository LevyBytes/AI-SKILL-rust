# `std::fmt::Sign` enum

```rust
pub enum Sign {
    Plus,
    Minus,
}
```

`std::fmt::Sign`, also `core::fmt::Sign`. Nightly-only: `formatting_options`.

The signedness of a [`Formatter`](formatter-struct/formatter-struct.md) (or of a [`FormattingOptions`](formatting-options-struct/formatting-options-struct.md)).

## Variants

- **`Plus`**: Represents the `+` flag.
- **`Minus`**: Represents the `-` flag.

## Trait implementations

```rust
impl Copy for Sign
impl Clone for Sign
impl Debug for Sign
impl StructuralPartialEq for Sign
impl PartialEq for Sign
impl Eq for Sign
```

Source: [`fmt`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/fmt/mod.rs#L265).
