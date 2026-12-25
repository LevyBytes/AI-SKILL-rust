# `clippy::manual_ignore_case_cmp` (perf)

Group: `clippy::perf`. Default level: warn. Added in: 1.84.0.

Message: manual case-insensitive ASCII comparison

## What it does

Checks for manual case-insensitive ASCII comparison.

## Why is this bad?

The `eq_ignore_ascii_case` method is faster because it does not allocate
memory for the new strings, and it is more readable.

## Example

```rust,no_run
fn compare(a: &str, b: &str) -> bool {
    a.to_ascii_lowercase() == b.to_ascii_lowercase() || a.to_ascii_lowercase() == "abc"
}
```

Use instead:

```rust,no_run
fn compare(a: &str, b: &str) -> bool {
    a.eq_ignore_ascii_case(b) || a.eq_ignore_ascii_case("abc")
}
```

Source: [`manual_ignore_case_cmp.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/manual_ignore_case_cmp.rs#L16).
