# `clippy::derive_partial_eq_without_eq` (nursery)

Group: `clippy::nursery`. Default level: allow. Added in: 1.63.0.

Message: deriving `PartialEq` on a type that can implement `Eq`, without implementing `Eq`

## What it does

Checks for types that derive `PartialEq` and could implement `Eq`.

## Why is this bad?

If a type `T` derives `PartialEq` and all of its members implement `Eq`,
then `T` can always implement `Eq`. Implementing `Eq` allows `T` to be used
in APIs that require `Eq` types. It also allows structs containing `T` to derive
`Eq` themselves.

## Example

```rust,no_run
#[derive(PartialEq)]
struct Foo {
    i_am_eq: i32,
    i_am_eq_too: Vec<String>,
}
```

Use instead:

```rust,no_run
#[derive(PartialEq, Eq)]
struct Foo {
    i_am_eq: i32,
    i_am_eq_too: Vec<String>,
}
```

Source: [`derive/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/derive/mod.rs#L63).
