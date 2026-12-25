# `clippy::uninhabited_references` (nursery)

Group: `clippy::nursery`. Default level: allow. Added in: 1.76.0.

Message: reference to uninhabited type

## What it does

It detects references to uninhabited types, such as `!` and
warns when those are either dereferenced or returned from a function.

## Why is this bad?

Dereferencing a reference to an uninhabited type would create
an instance of such a type, which cannot exist. This constitutes
undefined behaviour. Such a reference could have been created
by `unsafe` code.

## Example

The following function can return a reference to an uninhabited type
(`Infallible`) because it uses `unsafe` code to create it. However,
the user of such a function could dereference the return value and
trigger an undefined behavior from safe code.

```rust,no_run
fn create_ref() -> &'static std::convert::Infallible {
    unsafe { std::mem::transmute(&()) }
}
```

Source: [`uninhabited_references.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/uninhabited_references.rs#L9).
