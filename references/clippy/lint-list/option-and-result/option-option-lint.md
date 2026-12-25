# `clippy::option_option` (pedantic)

Group: `clippy::pedantic`. Default level: allow. Added in: pre 1.29.0.

Message: usage of `Option<Option<T>>`

## What it does

Checks for usage of `Option<Option<_>>` in function signatures and type
definitions

## Why is this bad?

`Option<_>` represents an optional value. `Option<Option<_>>`
represents an optional value which itself wraps an optional. This is logically the
same thing as an optional value but has an unneeded extra level of wrapping.

If you have a case where `Some(Some(_))`, `Some(None)` and `None` are distinct cases,
consider a custom `enum` instead, with clear names for each case.

## Example

```rust,no_run
fn get_data() -> Option<Option<u32>> {
    None
}
```

Better:

```rust,no_run
pub enum Contents {
    Data(Vec<u8>), // Was Some(Some(Vec<u8>))
    NotYetFetched, // Was Some(None)
    None,          // Was None
}

fn get_data() -> Contents {
    Contents::None
}
```

## Configuration

- [`avoid-breaking-exported-api`](../../configuration/lint-configuration/public-api-and-item-scope-options.md#avoid-breaking-exported-api) (default: `true`)

Source: [`types/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/types/mod.rs#L120).
