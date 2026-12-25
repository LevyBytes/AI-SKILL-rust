# `clippy::partialeq_to_none` (style)

Group: `clippy::style`. Default level: warn. Added in: 1.65.0.

Message: Binary comparison to `Option<T>::None` relies on `T: PartialEq`, which is unneeded

## What it does

Checks for binary comparisons to a literal `Option::None`.

## Why is this bad?

A programmer checking if some `foo` is `None` via a comparison `foo == None`
is usually inspired from other programming languages (e.g. `foo is None`
in Python).
Checking if a value of type `Option<T>` is (not) equal to `None` in that
way relies on `T: PartialEq` to do the comparison, which is unneeded.

## Example

```rust,no_run
fn foo(f: Option<u32>) -> &'static str {
    if f != None { "yay" } else { "nay" }
}
```

Use instead:

```rust,no_run
fn foo(f: Option<u32>) -> &'static str {
    if f.is_some() { "yay" } else { "nay" }
}
```

Source: [`partialeq_to_none.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/partialeq_to_none.rs#L9).
