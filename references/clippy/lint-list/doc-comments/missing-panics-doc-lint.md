# `clippy::missing_panics_doc` (pedantic)

Group: `clippy::pedantic`. Default level: allow. Added in: 1.51.0.

Message: `pub fn` may panic without `# Panics` in doc comment

## What it does

Checks the doc comments of publicly visible functions that
may panic and warns if there is no `# Panics` section.

## Why is this bad?

Documenting the scenarios in which panicking occurs
can help callers who do not want to panic to avoid those situations.

## Examples

Since the following function may panic it has a `# Panics` section in
its doc comment:

```rust,no_run
/// # Panics
///
/// Will panic if y is 0
pub fn divide_by(x: i32, y: i32) -> i32 {
    if y == 0 {
        panic!("Cannot divide by 0")
    } else {
        x / y
    }
}
```

Individual panics within a function can be ignored with `#[expect]` or
`#[allow]`:

```rust,no_run
# use std::num::NonZeroUsize;
pub fn will_not_panic(x: usize) {
    #[expect(clippy::missing_panics_doc, reason = "infallible")]
    let y = NonZeroUsize::new(1).unwrap();

    // If any panics are added in the future the lint will still catch them
}
```

## Configuration

- [`check-private-items`](../../configuration/lint-configuration/documentation-and-comments/missing-documentation-checks.md#check-private-items) (default: `false`)

Source: [`doc/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/doc/mod.rs#L452).
