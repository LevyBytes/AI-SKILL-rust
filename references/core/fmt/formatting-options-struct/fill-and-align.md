# `FormattingOptions`: `fill`, `align` and their getters

## `fill`

```rust
pub const fn fill(&mut self, fill: char) -> &mut Self
```

`impl FormattingOptions`. Nightly-only: `formatting_options`.

Sets the fill character.

The optional fill character and alignment is provided normally in
conjunction with the width parameter. This indicates that if the value
being formatted is smaller than width some extra characters will be
printed around it.

## `align`

```rust
pub const fn align(&mut self, align: Option<Alignment>) -> &mut Self
```

`impl FormattingOptions`. Nightly-only: `formatting_options`.

Sets or removes the alignment.

The alignment specifies how the value being formatted should be
positioned if it is smaller than the width of the formatter.

## `get_fill`

```rust
pub const fn get_fill(&self) -> char
```

`impl FormattingOptions`. Nightly-only: `formatting_options`.

Returns the current fill character.

## `get_align`

```rust
pub const fn get_align(&self) -> Option<Alignment>
```

`impl FormattingOptions`. Nightly-only: `formatting_options`.

Returns the current alignment.

Source: [`fmt`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/fmt/mod.rs#L402).
