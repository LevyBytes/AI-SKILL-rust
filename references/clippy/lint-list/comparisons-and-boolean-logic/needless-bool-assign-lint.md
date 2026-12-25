# `clippy::needless_bool_assign` (complexity)

Group: `clippy::complexity`. Default level: warn. Added in: 1.71.0.

Message: setting the same boolean variable in both branches of an if-statement

## What it does

Checks for expressions of the form `if c { x = true } else { x = false }`
(or vice versa) and suggest assigning the variable directly from the
condition.

## Why is this bad?

Redundant code.

## Example

```rust,ignore
# fn must_keep(x: i32, y: i32) -> bool { x == y }
# let x = 32; let y = 10;
# let mut skip: bool;
if must_keep(x, y) {
    skip = false;
} else {
    skip = true;
}
```

Use instead:

```rust,ignore
# fn must_keep(x: i32, y: i32) -> bool { x == y }
# let x = 32; let y = 10;
# let mut skip: bool;
skip = !must_keep(x, y);
```

Source: [`needless_bool.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/needless_bool.rs#L73).
