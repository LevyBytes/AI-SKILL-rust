# `clippy::unnecessary_safety_comment` (restriction)

Group: `clippy::restriction`. Default level: allow. Added in: 1.67.0.

Message: annotating safe code with a safety comment

## What it does

Checks for `// SAFETY: ` comments on safe code.

## Why restrict this?

Safe code has no safety requirements, so there is no need to
describe safety invariants.

## Example

```rust,no_run
use std::ptr::NonNull;
let a = &mut 42;

// SAFETY: references are guaranteed to be non-null.
let ptr = NonNull::new(a).unwrap();
```

Use instead:

```rust,no_run
use std::ptr::NonNull;
let a = &mut 42;

let ptr = NonNull::new(a).unwrap();
```

Source: [`undocumented_unsafe_blocks.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/undocumented_unsafe_blocks.rs#L66).
