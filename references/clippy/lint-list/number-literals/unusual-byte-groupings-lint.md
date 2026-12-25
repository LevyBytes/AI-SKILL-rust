# `clippy::unusual_byte_groupings` (style)

Group: `clippy::style`. Default level: warn. Added in: 1.49.0.

Message: binary or hex literals that aren't grouped by four

## What it does

Warns if hexadecimal or binary literals are not grouped
by nibble or byte.

## Why is this bad?

Negatively impacts readability.

## Example

```rust,no_run
let x: u32 = 0xFFF_FFF;
let y: u8 = 0b01_011_101;
```

Source: [`literal_representation.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/literal_representation.rs#L128).
