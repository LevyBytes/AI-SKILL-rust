# `clippy::shadow_unrelated` (restriction)

Group: `clippy::restriction`. Default level: allow. Added in: pre 1.29.0.

Message: rebinding a name without even using the original value

## What it does

Checks for bindings that shadow other bindings already in
scope, either without an initialization or with one that does not even use
the original value.

## Why restrict this?

Shadowing a binding with a closely related one is part of idiomatic Rust,
but shadowing a binding by accident with an unrelated one may indicate a mistake.

Additionally, name shadowing in general can hurt readability, especially in
large code bases, because it is easy to lose track of the active binding at
any place in the code. If linting against all shadowing is desired, you may wish
to use the `shadow_same` and `shadow_reuse` lints as well.

## Example

```rust,no_run
# let y = 1;
# let z = 2;
let x = y;
let x = z; // shadows the earlier binding
```

Use instead:

```rust,no_run
# let y = 1;
# let z = 2;
let x = y;
let w = z; // use different variable name
```

Source: [`shadow.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/shadow.rs#L72).
