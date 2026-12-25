# `std::fmt::Alignment` enum

```rust
pub enum Alignment {
    Left,
    Right,
    Center,
}
```

`std::fmt::Alignment`, also `core::fmt::Alignment`. Stable since 1.28.0.

Possible alignments returned by `Formatter::align`

## Variants

- **`Left`**: Indication that contents should be left-aligned.
- **`Right`**: Indication that contents should be right-aligned.
- **`Center`**: Indication that contents should be center-aligned.

## Trait implementations

```rust
impl Copy for Alignment
impl Clone for Alignment
impl Debug for Alignment
impl StructuralPartialEq for Alignment
impl PartialEq for Alignment
impl Eq for Alignment
```

Source: [`fmt`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/fmt/mod.rs#L27).
