# `clippy::missing_const_for_fn` (nursery)

Group: `clippy::nursery`. Default level: allow. Added in: 1.34.0.

Message: Lint functions definitions that could be made `const fn`

## What it does

Suggests the use of `const` in functions and methods where possible.

## Why is this bad?

Not having the function const prevents callers of the function from being const as well.

## Known problems

Const functions are currently still being worked on, with some features only being available
on nightly. This lint does not consider all edge cases currently and the suggestions may be
incorrect if you are using this lint on stable.

Also, the lint only runs one pass over the code. Consider these two non-const functions:

```rust,no_run
fn a() -> i32 {
    0
}
fn b() -> i32 {
    a()
}
```

When running Clippy, the lint will only suggest to make `a` const, because `b` at this time
can't be const as it calls a non-const function. Making `a` const and running Clippy again,
will suggest to make `b` const, too.

If you are marking a public function with `const`, removing it again will break API compatibility.

## Example

```rust,no_run
# struct Foo {
#     random_number: usize,
# }
# impl Foo {
fn new() -> Self {
    Self { random_number: 42 }
}
# }
```

Could be a const fn:

```rust,no_run
# struct Foo {
#     random_number: usize,
# }
# impl Foo {
const fn new() -> Self {
    Self { random_number: 42 }
}
# }
```

## Configuration

- [`msrv`](../../configuration/lint-configuration/msrv.md) (default: `current version`)

Source: [`missing_const_for_fn.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/missing_const_for_fn.rs#L18).
