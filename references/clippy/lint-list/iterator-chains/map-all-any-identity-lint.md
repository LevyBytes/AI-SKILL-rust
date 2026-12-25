# `clippy::map_all_any_identity` (complexity)

Group: `clippy::complexity`. Default level: warn. Added in: 1.84.0.

Message: combine `.map(_)` followed by `.all(identity)`/`.any(identity)` into a single call

## What it does

Checks for usage of `.map(…)`, followed by `.all(identity)` or `.any(identity)`.

## Why is this bad?

The `.all(…)` or `.any(…)` methods can be called directly in place of `.map(…)`.

## Example

```rust
# let mut v = [""];
let e1 = v.iter().map(|s| s.is_empty()).all(|a| a);
let e2 = v.iter().map(|s| s.is_empty()).any(std::convert::identity);
```

Use instead:

```rust
# let mut v = [""];
let e1 = v.iter().all(|s| s.is_empty());
let e2 = v.iter().any(|s| s.is_empty());
```

Source: [`methods/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/methods/mod.rs#L2185).
