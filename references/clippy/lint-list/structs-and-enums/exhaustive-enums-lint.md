# `clippy::exhaustive_enums` (restriction)

Group: `clippy::restriction`. Default level: allow. Added in: 1.51.0.

Message: detects exported enums that have not been marked #\[non_exhaustive\]

## What it does

Warns on any exported `enum`s that are not tagged `#[non_exhaustive]`

## Why restrict this?

Making an `enum` exhaustive is a stability commitment: adding a variant is a breaking change.
A project may wish to ensure that there are no exhaustive enums or that every exhaustive
`enum` is explicitly `#[allow]`ed.

## Example

```rust,no_run
enum Foo {
    Bar,
    Baz
}
```

Use instead:

```rust,no_run
#[non_exhaustive]
enum Foo {
    Bar,
    Baz
}
```

Source: [`exhaustive_items.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/exhaustive_items.rs#L8).
