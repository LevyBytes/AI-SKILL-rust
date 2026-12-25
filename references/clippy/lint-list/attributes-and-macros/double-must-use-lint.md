# `clippy::double_must_use` (style)

Group: `clippy::style`. Default level: warn. Added in: 1.40.0.

Message: `#[must_use]` attribute on a `#[must_use]`-returning function / method

## What it does

Checks for a `#[must_use]` attribute without
further information on functions and methods that return a type already
considered as `#[must_use]`.

## Why is this bad?

The attribute isn't needed. Not using the result
will already be reported. Alternatively, one can add some text to the
attribute to improve the lint message.

## Examples

```rust,no_run
#[must_use]
fn double_must_use() -> Result<(), ()> {
    unimplemented!();
}
```

## Note

The compiler may consider a type as being indirectly `#[must_use]`. For
example, although `Box<_>` itself is not `#[must_use]`, `Box<T>` will be
considered `#[must_use]` if `T` is.

Source: [`functions/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/functions/mod.rs#L23).
