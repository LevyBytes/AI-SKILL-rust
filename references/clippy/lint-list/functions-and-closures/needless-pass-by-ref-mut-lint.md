# `clippy::needless_pass_by_ref_mut` (nursery)

Group: `clippy::nursery`. Default level: allow. Added in: 1.73.0.

Message: using a `&mut` argument when it's not mutated

## What it does

Check if a `&mut` function argument is actually used mutably.

Be careful if the function is publicly reexported as it would break compatibility with
users of this function, when the users pass this function as an argument.

## Why is this bad?

Less `mut` means less fights with the borrow checker. It can also lead to more
opportunities for parallelization.

## Example

```rust,no_run
fn foo(y: &mut i32) -> i32 {
    12 + *y
}
```

Use instead:

```rust,no_run
fn foo(y: &i32) -> i32 {
    12 + *y
}
```

## Configuration

- [`avoid-breaking-exported-api`](../../configuration/lint-configuration/public-api-and-item-scope-options.md#avoid-breaking-exported-api) (default: `true`)

Source: [`needless_pass_by_ref_mut.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/needless_pass_by_ref_mut.rs#L23).
