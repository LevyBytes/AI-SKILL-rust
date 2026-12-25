# `clippy::needless_option_as_deref` (complexity)

Group: `clippy::complexity`. Default level: warn. Added in: 1.57.0.

Message: no-op use of `deref` or `deref_mut` method to `Option`.

## What it does

Checks for no-op uses of `Option::{as_deref, as_deref_mut}`,
for example, `Option<&T>::as_deref()` returns the same type.

## Why is this bad?

Redundant code and improving readability.

## Example

```rust,no_run
let a = Some(&1);
let b = a.as_deref(); // goes from Option<&i32> to Option<&i32>
```

Use instead:

```rust,no_run
let a = Some(&1);
let b = a;
```

Source: [`methods/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/methods/mod.rs#L2655).
