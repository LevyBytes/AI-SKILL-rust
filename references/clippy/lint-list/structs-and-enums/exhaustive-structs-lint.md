# `clippy::exhaustive_structs` (restriction)

Group: `clippy::restriction`. Default level: allow. Added in: 1.51.0.

Message: detects exported structs that have not been marked #\[non_exhaustive\]

## What it does

Warns on any exported `struct`s that are not tagged `#[non_exhaustive]`

## Why restrict this?

Making a `struct` exhaustive is a stability commitment: adding a field is a breaking change.
A project may wish to ensure that there are no exhaustive structs or that every exhaustive
`struct` is explicitly `#[allow]`ed.

## Example

```rust,no_run
struct Foo {
    bar: u8,
    baz: String,
}
```

Use instead:

```rust,no_run
#[non_exhaustive]
struct Foo {
    bar: u8,
    baz: String,
}
```

Source: [`exhaustive_items.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/exhaustive_items.rs#L38).
