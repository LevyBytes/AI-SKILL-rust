# `clippy::ok_expect` (style)

Group: `clippy::style`. Default level: warn. Added in: pre 1.29.0.

Message: using `ok().expect()`, which gives worse error messages than calling `expect` directly on the Result

## What it does

Checks for usage of `ok().expect(..)`.

Note: This lint only triggers for code marked compatible
with versions of the compiler older than Rust 1.82.0.

## Why is this bad?

Because you usually call `expect()` on the `Result`
directly to get a better error message.

## Example

```rust,no_run
# let x = Ok::<_, ()>(());
x.ok().expect("why did I do this again?");
```

Use instead:

```rust,no_run
# let x = Ok::<_, ()>(());
x.expect("why did I do this again?");
```

Source: [`methods/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/methods/mod.rs#L2857).
