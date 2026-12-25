# `clippy::misnamed_getters` (suspicious)

Group: `clippy::suspicious`. Default level: warn. Added in: 1.67.0.

Message: getter method returning the wrong field

## What it does

Checks for getter methods that return a field that doesn't correspond
to the name of the method, when there is a field's whose name matches that of the method.

## Why is this bad?

It is most likely that such a method is a bug caused by a typo or by copy-pasting.

## Example

```rust,no_run
struct A {
    a: String,
    b: String,
}

impl A {
    fn a(&self) -> &str{
        &self.b
    }
}
```

Use instead:

```rust,no_run
struct A {
    a: String,
    b: String,
}

impl A {
    fn a(&self) -> &str{
        &self.a
    }
}
```

Source: [`functions/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/functions/mod.rs#L104).
