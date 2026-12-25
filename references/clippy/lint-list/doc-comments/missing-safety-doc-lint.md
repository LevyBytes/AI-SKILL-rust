# `clippy::missing_safety_doc` (style)

Group: `clippy::style`. Default level: warn. Added in: 1.39.0.

Message: `pub unsafe fn` without `# Safety` docs

## What it does

Checks for the doc comments of publicly visible
unsafe functions and warns if there is no `# Safety` section.

## Why is this bad?

Unsafe functions should document their safety
preconditions, so that users can be sure they are using them safely.

## Examples

```rust,no_run
# type Universe = ();
/// This function should really be documented
pub unsafe fn start_apocalypse(u: &mut Universe) {
    unimplemented!();
}
```

At least write a line about safety:

```rust,no_run
# type Universe = ();
/// # Safety
///
/// This function should not be called before the horsemen are ready.
pub unsafe fn start_apocalypse(u: &mut Universe) {
    unimplemented!();
}
```

## Configuration

- [`check-private-items`](../../configuration/lint-configuration/documentation-and-comments/missing-documentation-checks.md#check-private-items) (default: `false`)

Source: [`doc/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/doc/mod.rs#L496).
