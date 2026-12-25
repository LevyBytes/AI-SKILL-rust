# `clippy::needless_late_init` (style)

Group: `clippy::style`. Default level: warn. Added in: 1.59.0.

Message: late initializations that can be replaced by a `let` statement with an initializer

## What it does

Checks for late initializations that can be replaced by a `let` statement
with an initializer.

## Why is this bad?

Assigning in the `let` statement is less repetitive.

## Example

```rust,no_run
let a;
a = 1;

let b;
match 3 {
    0 => b = "zero",
    1 => b = "one",
    _ => b = "many",
}

let c;
if true {
    c = 1;
} else {
    c = -1;
}
```

Use instead:

```rust,no_run
let a = 1;

let b = match 3 {
    0 => "zero",
    1 => "one",
    _ => "many",
};

let c = if true {
    1
} else {
    -1
};
```

## Configuration

- [`check-grouped-late-init`](../../configuration/lint-configuration/code-style/initialization-and-let-else-options.md#check-grouped-late-init): Whether to check for grouped late initializations from multiple `let` statements. (default: `true`)

Source: [`needless_late_init.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/needless_late_init.rs#L17).
