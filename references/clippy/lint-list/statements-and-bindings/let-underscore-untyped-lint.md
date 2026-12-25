# `clippy::let_underscore_untyped` (restriction)

Group: `clippy::restriction`. Default level: allow. Added in: 1.69.0.

Message: non-binding `let` without a type annotation

## What it does

Checks for `let _ = <expr>` without a type annotation, and suggests to either provide one,
or remove the `let` keyword altogether.

## Why restrict this?

The `let _ = <expr>` expression ignores the value of `<expr>`, but will continue to do so even
if the type were to change, thus potentially introducing subtle bugs. By supplying a type
annotation, one will be forced to re-visit the decision to ignore the value in such cases.

## Known problems

The `_ = <expr>` is not properly supported by some tools (e.g. IntelliJ) and may seem odd
to many developers. This lint also partially overlaps with the other `let_underscore_*`
lints.

## Example

```rust,no_run
fn foo() -> Result<u32, ()> {
    Ok(123)
}
let _ = foo();
```

Use instead:

```rust,no_run
fn foo() -> Result<u32, ()> {
    Ok(123)
}
// Either provide a type annotation:
let _: Result<u32, ()> = foo();
// …or drop the let keyword:
_ = foo();
```

Source: [`let_underscore.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/let_underscore.rs#L91).
