# `clippy::mut_mut` (pedantic)

Group: `clippy::pedantic`. Default level: allow. Added in: pre 1.29.0.

Message: usage of double mut-refs, e.g., `&mut &mut ...`

## What it does

Checks for instances of `mut mut` references.

## Why is this bad?

This is usually just a typo or a misunderstanding of how references work.

## Example

```rust,no_run
let x = &mut &mut 1;

let mut x = &mut 1;
let y = &mut x;

fn foo(x: &mut &mut u32) {}
```

Use instead

```rust,no_run
let x = &mut 1;

let mut x = &mut 1;
let y = &mut *x; // reborrow

fn foo(x: &mut u32) {}
```

Source: [`mut_mut.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/mut_mut.rs#L9).
