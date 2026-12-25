# `clippy::shadow_same` (restriction)

Group: `clippy::restriction`. Default level: allow. Added in: pre 1.29.0.

Message: rebinding a name to itself, e.g., `let mut x = &mut x`

## What it does

Checks for bindings that shadow other bindings already in
scope, while just changing reference level or mutability.

## Why restrict this?

To require that what are formally distinct variables be given distinct names.

See also `shadow_reuse` and `shadow_unrelated` for other restrictions on shadowing.

## Example

```rust,no_run
# let x = 1;
let x = &x;
```

Use instead:

```rust,no_run
# let x = 1;
let y = &x; // use different variable name
```

Source: [`shadow.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/shadow.rs#L45).
