# `clippy::unnecessary_safety_doc` (restriction)

Group: `clippy::restriction`. Default level: allow. Added in: 1.67.0.

Message: `pub fn` or `pub trait` with `# Safety` docs

## What it does

Checks for the doc comments of publicly visible
safe functions and traits and warns if there is a `# Safety` section.

## Why restrict this?

Safe functions and traits are safe to implement and therefore do not
need to describe safety preconditions that users are required to uphold.

## Examples

```rust,no_run
# type Universe = ();
/// # Safety
///
/// This function should not be called before the horsemen are ready.
pub fn start_apocalypse_but_safely(u: &mut Universe) {
    unimplemented!();
}
```

The function is safe, so there shouldn't be any preconditions
that have to be explained for safety reasons.

```rust,no_run
# type Universe = ();
/// This function should really be documented
pub fn start_apocalypse(u: &mut Universe) {
    unimplemented!();
}
```

## Configuration

- [`check-private-items`](../../configuration/lint-configuration/documentation-and-comments/missing-documentation-checks.md#check-private-items) (default: `false`)

Source: [`doc/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/doc/mod.rs#L671).
