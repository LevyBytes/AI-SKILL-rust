# `clippy::enum_variant_names` (style)

Group: `clippy::style`. Default level: warn. Added in: pre 1.29.0.

Message: enums where all variants share a prefix/postfix

## What it does

Detects enumeration variants that are prefixed or suffixed
by the same characters.

## Why is this bad?

Enumeration variant names should specify their variant,
not repeat the enumeration name.

## Limitations

Characters with no casing will be considered when comparing prefixes/suffixes
This applies to numbers and non-ascii characters without casing
e.g. `Foo1` and `Foo2` is considered to have different prefixes
(the prefixes are `Foo1` and `Foo2` respectively), as also `Bar螃`, `Bar蟹`

## Example

```rust,no_run
enum Cake {
    BlackForestCake,
    HummingbirdCake,
    BattenbergCake,
}
```

Use instead:

```rust,no_run
enum Cake {
    BlackForest,
    Hummingbird,
    Battenberg,
}
```

## Configuration

- [`avoid-breaking-exported-api`](../../configuration/lint-configuration/public-api-and-item-scope-options.md#avoid-breaking-exported-api) (default: `true`)
- [`enum-variant-name-threshold`](../../configuration/lint-configuration/naming/repeated-prefixes-in-names.md#enum-variant-name-threshold): The minimum number of enum variants for the lints about variant names to trigger (default: `3`)

Source: [`item_name_repetitions.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/item_name_repetitions.rs#L10).
