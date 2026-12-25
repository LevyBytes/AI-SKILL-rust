# `clippy::clone_on_ref_ptr` (restriction)

Group: `clippy::restriction`. Default level: allow. Added in: pre 1.29.0.

Message: using `clone` on a ref-counted pointer

## What it does

Checks for usage of `.clone()` on a ref-counted pointer,
(`Rc`, `Arc`, `rc::Weak`, or `sync::Weak`), and suggests calling Clone via unified
function syntax instead (e.g., `Rc::clone(foo)`).

## Why restrict this?

Calling `.clone()` on an `Rc`, `Arc`, or `Weak`
can obscure the fact that only the pointer is being cloned, not the underlying
data.

## Example

```rust,no_run
# use std::rc::Rc;
let x = Rc::new(1);

x.clone();
```

Use instead:

```rust,no_run
# use std::rc::Rc;
# let x = Rc::new(1);
Rc::clone(&x);
```

Source: [`methods/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/methods/mod.rs#L440).
