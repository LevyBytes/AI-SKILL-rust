# `clippy::used_underscore_binding` (pedantic)

Group: `clippy::pedantic`. Default level: allow. Added in: pre 1.29.0.

Message: using a binding which is prefixed with an underscore

## What it does

Checks for the use of bindings with a single leading
underscore.

## Why is this bad?

A single leading underscore is usually used to indicate
that a binding will not be used. Using such a binding breaks this
expectation.

## Known problems

The lint does not work properly with desugaring and
macro, it has been allowed in the meantime.

## Example

```rust,no_run
let _x = 0;
let y = _x + 1; // Here we are using `_x`, even though it has a leading
                // underscore. We should rename `_x` to `x`
```

Source: [`misc.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/misc.rs#L33).
