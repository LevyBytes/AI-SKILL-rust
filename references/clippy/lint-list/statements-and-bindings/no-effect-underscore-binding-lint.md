# `clippy::no_effect_underscore_binding` (pedantic)

Group: `clippy::pedantic`. Default level: allow. Added in: 1.58.0.

Message: binding to `_` prefixed variable with no side-effect

## What it does

Checks for binding to underscore prefixed variable without side-effects.

## Why is this bad?

Unlike dead code, these bindings are actually
executed. However, as they have no effect and shouldn't be used further on, all they
do is make the code less readable.

## Example

```rust,ignore
let _i_serve_no_purpose = 1;
```

Source: [`no_effect.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/no_effect.rs#L37).
