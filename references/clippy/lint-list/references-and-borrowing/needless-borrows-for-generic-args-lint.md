# `clippy::needless_borrows_for_generic_args` (style)

Group: `clippy::style`. Default level: warn. Added in: 1.74.0.

Message: taking a reference that is going to be automatically dereferenced

## What it does

Checks for borrow operations (`&`) that are used as a generic argument to a
function when the borrowed value could be used.

## Why is this bad?

Suggests that the receiver of the expression borrows
the expression.

## Known problems

The lint cannot tell when the implementation of a trait
for `&T` and `T` do different things. Removing a borrow
in such a case can change the semantics of the code.

## Example

```rust,no_run
fn f(_: impl AsRef<str>) {}

let x = "foo";
f(&x);
```

Use instead:

```rust,no_run
fn f(_: impl AsRef<str>) {}

let x = "foo";
f(x);
```

Source: [`needless_borrows_for_generic_args.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/needless_borrows_for_generic_args.rs#L24).
