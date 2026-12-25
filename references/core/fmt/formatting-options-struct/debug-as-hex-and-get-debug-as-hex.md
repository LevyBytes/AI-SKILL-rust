# `FormattingOptions`: `debug_as_hex`, `get_debug_as_hex` and the `DebugAsHex` enum

## `debug_as_hex`

```rust
pub const fn debug_as_hex(&mut self, debug_as_hex: Option<DebugAsHex>) -> &mut Self
```

`impl FormattingOptions`. Nightly-only: `formatting_options`.

Specifies whether the [`Debug`](../debug-trait/debug-trait.md) trait should use lower-/upper-case
hexadecimal or normal integers

## `get_debug_as_hex`

```rust
pub const fn get_debug_as_hex(&self) -> Option<DebugAsHex>
```

`impl FormattingOptions`. Nightly-only: `formatting_options`.

Returns the current `x?` or `X?` flag.

## `DebugAsHex` enum

```rust
pub enum DebugAsHex {
    Lower,
    Upper,
}
```

`std::fmt::DebugAsHex`, also `core::fmt::DebugAsHex`. Nightly-only: `formatting_options`.

Specifies whether the [`Debug`](../debug-trait/debug-trait.md) trait should use lower-/upper-case
hexadecimal or normal integers.

### Variants

- **`Lower`**: Use lower-case hexadecimal integers for the `Debug` trait (like [the `x?` type](../../../alloc/fmt/formatting-traits.md#formatting-traits)).
- **`Upper`**: Use upper-case hexadecimal integers for the `Debug` trait (like [the `X?` type](../../../alloc/fmt/formatting-traits.md#formatting-traits)).

### Trait implementations

```rust
impl Copy for DebugAsHex
impl Clone for DebugAsHex
impl Debug for DebugAsHex
impl StructuralPartialEq for DebugAsHex
impl PartialEq for DebugAsHex
impl Eq for DebugAsHex
```

Source: [`fmt`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/fmt/mod.rs#L461).
