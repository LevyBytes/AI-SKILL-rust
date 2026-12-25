# `clippy::if_not_else` (pedantic)

Group: `clippy::pedantic`. Default level: allow. Added in: pre 1.29.0.

Message: `if` branches that could be swapped so no negation operation is necessary on the condition

## What it does

Checks for usage of `!` or `!=` in an if condition with an
else branch.

## Why is this bad?

Negations reduce the readability of statements.

## Example

```rust,no_run
# let v: Vec<usize> = vec![];
# fn a() {}
# fn b() {}
if !v.is_empty() {
    a()
} else {
    b()
}
```

Could be written:

```rust,no_run
# let v: Vec<usize> = vec![];
# fn a() {}
# fn b() {}
if v.is_empty() {
    b()
} else {
    a()
}
```

Source: [`if_not_else.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/if_not_else.rs#L10).
