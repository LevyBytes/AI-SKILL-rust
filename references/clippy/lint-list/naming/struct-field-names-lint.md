# `clippy::struct_field_names` (pedantic)

Group: `clippy::pedantic`. Default level: allow. Added in: 1.75.0.

Message: structs where all fields share a prefix/postfix or contain the name of the struct

## What it does

Detects struct fields that are prefixed or suffixed
by the same characters or the name of the struct itself.

## Why is this bad?

Information common to all struct fields is better represented in the struct name.

## Limitations

Characters with no casing will be considered when comparing prefixes/suffixes
This applies to numbers and non-ascii characters without casing
e.g. `foo1` and `foo2` is considered to have different prefixes
(the prefixes are `foo1` and `foo2` respectively), as also `bar螃`, `bar蟹`

## Example

```rust,no_run
struct Cake {
    cake_sugar: u8,
    cake_flour: u8,
    cake_eggs: u8
}
```

Use instead:

```rust,no_run
struct Cake {
    sugar: u8,
    flour: u8,
    eggs: u8
}
```

## Configuration

- [`struct-field-name-threshold`](../../configuration/lint-configuration/naming/repeated-prefixes-in-names.md#struct-field-name-threshold): The minimum number of struct fields for the lints about field names to trigger (default: `3`)

Source: [`item_name_repetitions.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/item_name_repetitions.rs#L122).
