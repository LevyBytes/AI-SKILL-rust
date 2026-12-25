# `clippy::suspicious_splitn` (correctness)

Group: `clippy::correctness`. Default level: deny. Added in: 1.54.0.

Message: checks for `.splitn(0, ..)` and `.splitn(1, ..)`

## What it does

Checks for calls to [`splitn`]
(https://doc.rust-lang.org/std/primitive.str.html#method.splitn) and
related functions with either zero or one splits.

## Why is this bad?

These calls don't actually split the value and are
likely to be intended as a different number.

## Example

```rust,no_run
# let s = "";
for x in s.splitn(1, ":") {
    // ..
}
```

Use instead:

```rust,no_run
# let s = "";
for x in s.splitn(2, ":") {
    // ..
}
```

Source: [`methods/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/methods/mod.rs#L3948).
