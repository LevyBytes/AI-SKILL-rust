# `clippy::redundant_pattern` (style)

Group: `clippy::style`. Default level: warn. Added in: pre 1.29.0.

Message: using `name @ _` in a pattern

## What it does

Checks for patterns in the form `name @ _`.

## Why is this bad?

It's almost always more readable to just use direct
bindings.

## Example

```rust,no_run
# let v = Some("abc");
match v {
    Some(x) => (),
    y @ _ => (),
}
```

Use instead:

```rust,no_run
# let v = Some("abc");
match v {
    Some(x) => (),
    y => (),
}
```

Source: [`misc_early/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/misc_early/mod.rs#L95).
