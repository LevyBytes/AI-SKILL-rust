# `clippy::shadow_reuse` (restriction)

Group: `clippy::restriction`. Default level: allow. Added in: pre 1.29.0.

Message: rebinding a name to an expression that reuses the original value, e.g., `let x = x + 1`

## What it does

Checks for bindings that shadow other bindings already in
scope, while reusing the original value.

## Why restrict this?

Some argue that name shadowing like this hurts readability,
because a value may be bound to different things depending on position in
the code.

See also `shadow_same` and `shadow_unrelated` for other restrictions on shadowing.

## Example

```rust,no_run
let x = 2;
let x = x + 1;
```

use different variable name:

```rust,no_run
let x = 2;
let y = x + 1;
```

Source: [`shadow.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/shadow.rs#L17).
