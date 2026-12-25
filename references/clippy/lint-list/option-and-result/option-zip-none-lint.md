# `clippy::option_zip_none` (suspicious)

Group: `clippy::suspicious`. Default level: warn. Added in: 1.99.0.

Message: calling `.zip(None)` on an `Option` always returns `None`

## What it does

Checks for calls of the form `Option::zip(_, None)` or `Option::zip(None, _)`.

## Why is this bad?

`Option::zip` with `None` always returns `None`.

## Example

```rust,ignore
let foo = Some(5);
foo.zip(None);
```

Use instead:

```rust,ignore
None
```

Source: [`methods/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/methods/mod.rs#L2987).
