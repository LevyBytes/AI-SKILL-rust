# `clippy::cmp_owned` (perf)

Group: `clippy::perf`. Default level: warn. Added in: pre 1.29.0.

Message: creating owned instances for comparing with others, e.g., `x == "foo".to_string()`

## What it does

Checks for conversions to owned values just for the sake
of a comparison.

## Why is this bad?

The comparison can operate on a reference, so creating
an owned value effectively throws it away directly afterwards, which is
needlessly consuming code and heap space.

## Example

```rust,no_run
# let x = "foo";
# let y = String::from("foo");
if x.to_owned() == y {}
```

Use instead:

```rust,no_run
# let x = "foo";
# let y = String::from("foo");
if x == y {}
```

Source: [`operators/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/operators/mod.rs#L179).
