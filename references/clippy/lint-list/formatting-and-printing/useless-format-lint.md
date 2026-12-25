# `clippy::useless_format` (complexity)

Group: `clippy::complexity`. Default level: warn. Added in: pre 1.29.0.

Message: useless use of `format!`

## What it does

Checks for the use of `format!("string literal with no argument")` and `format!("{}", foo)` where `foo` is a string.

## Why is this bad?

There is no point of doing that. `format!("foo")` can
be replaced by `"foo".to_owned()` if you really need a `String`. The even
worse `&format!("foo")` is often encountered in the wild. `format!("{}", foo)` can be replaced by `foo.clone()` if `foo: String` or `foo.to_owned()`
if `foo: &str`.

## Examples

```rust,no_run
let foo = "foo";
format!("{}", foo);
```

Use instead:

```rust,no_run
let foo = "foo";
foo.to_owned();
```

Source: [`format.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/format.rs#L13).
