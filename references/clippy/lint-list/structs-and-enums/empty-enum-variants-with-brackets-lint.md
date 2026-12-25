# `clippy::empty_enum_variants_with_brackets` (restriction)

Group: `clippy::restriction`. Default level: allow. Added in: 1.77.0.

Message: finds enum variants with empty brackets

## What it does

Finds enum variants without fields that are declared with empty brackets.

## Why restrict this?

Empty brackets after a enum variant declaration are redundant and can be omitted,
and it may be desirable to do so consistently for style.

However, removing the brackets also introduces a public constant named after the variant,
so this is not just a syntactic simplification but an API change, and adding them back
is a *breaking* API change.

## Example

```rust,no_run
enum MyEnum {
    HasData(u8),
    HasNoData(),       // redundant parentheses
    NoneHereEither {}, // redundant braces
}
```

Use instead:

```rust,no_run
enum MyEnum {
    HasData(u8),
    HasNoData,
    NoneHereEither,
}
```

Source: [`empty_with_brackets.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/empty_with_brackets.rs#L16).
