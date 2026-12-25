# `clippy::unnecessary_get_then_check` (complexity)

Group: `clippy::complexity`. Default level: warn. Added in: 1.78.0.

Message: calling `.get().is_some()` or `.get().is_none()` instead of `.contains()` or `.contains_key()`

## What it does

Checks the usage of `.get().is_some()` or `.get().is_none()` on std map types.

## Why is this bad?

It can be done in one call with `.contains()`/`.contains_key()`.

## Example

```rust,no_run
# use std::collections::HashSet;
let s: HashSet<String> = HashSet::new();
if s.get("a").is_some() {
    // code
}
```

Use instead:

```rust,no_run
# use std::collections::HashSet;
let s: HashSet<String> = HashSet::new();
if s.contains("a") {
    // code
}
```

Source: [`methods/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/methods/mod.rs#L4380).
