# `clippy::needless_borrow` (style)

Group: `clippy::style`. Default level: warn. Added in: pre 1.29.0.

Message: taking a reference that is going to be automatically dereferenced

## What it does

Checks for address of operations (`&`) that are going to
be dereferenced immediately by the compiler.

## Why is this bad?

Suggests that the receiver of the expression borrows
the expression.

## Known problems

The lint cannot tell when the implementation of a trait
for `&T` and `T` do different things. Removing a borrow
in such a case can change the semantics of the code.

## Example

```rust,no_run
fn fun(_a: &i32) {}

let x: &i32 = &&&&&&5;
fun(&x);
```

Use instead:

```rust,no_run
# fn fun(_a: &i32) {}
let x: &i32 = &5;
fun(x);
```

## Past names

- `clippy::ref_in_deref`

## Configuration

- [`msrv`](../../configuration/lint-configuration/msrv.md) (default: `current version`)

Source: [`dereference.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/dereference.rs#L84).
