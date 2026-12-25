# `clippy::equatable_if_let` (nursery)

Group: `clippy::nursery`. Default level: allow. Added in: 1.57.0.

Message: using pattern matching instead of equality

## What it does

Checks for pattern matchings that can be expressed using equality.

## Why is this bad?

* It reads better and has less cognitive load because equality won't cause binding.
* It is a [Yoda condition](https://en.wikipedia.org/wiki/Yoda_conditions). Yoda conditions are widely
criticized for increasing the cognitive load of reading the code.
* Equality is a simple bool expression and can be merged with `&&` and `||` and
reuse if blocks

## Example

```rust,ignore
if let Some(2) = x {
    do_thing();
}
```

Use instead:

```rust,ignore
if x == Some(2) {
    do_thing();
}
```

Source: [`equatable_if_let.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/equatable_if_let.rs#L10).
