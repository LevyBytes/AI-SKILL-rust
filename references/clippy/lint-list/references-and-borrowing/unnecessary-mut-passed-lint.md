# `clippy::unnecessary_mut_passed` (style)

Group: `clippy::style`. Default level: warn. Added in: pre 1.29.0.

Message: an argument passed as a mutable reference although the callee only demands an immutable reference

## What it does

Detects passing a mutable reference to a function that only
requires an immutable reference.

## Why is this bad?

The mutable reference rules out all other references to
the value. Also the code misleads about the intent of the call site.

## Example

```rust,no_run
# let mut vec = Vec::new();
# let mut value = 5;
vec.push(&mut value);
```

Use instead:

```rust,no_run
# let mut vec = Vec::new();
# let value = 5;
vec.push(&value);
```

Source: [`unnecessary_mut_passed.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/unnecessary_mut_passed.rs#L10).
