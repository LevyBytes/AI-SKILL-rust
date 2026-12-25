# `clippy::unused_unit` (style)

Group: `clippy::style`. Default level: warn. Added in: 1.31.0.

Message: needless unit expression

## What it does

Checks for unit (`()`) expressions that can be removed.

## Why is this bad?

Such expressions add no value, but can make the code
less readable. Depending on formatting they can make a `break` or `return`
statement look like a function call.

## Example

```rust,no_run
fn return_unit() -> () {
    ()
}
```

is equivalent to

```rust,no_run
fn return_unit() {}
```

Source: [`unused_unit.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/unused_unit.rs#L16).
