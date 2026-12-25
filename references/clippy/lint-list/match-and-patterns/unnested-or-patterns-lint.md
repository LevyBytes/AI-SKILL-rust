# `clippy::unnested_or_patterns` (pedantic)

Group: `clippy::pedantic`. Default level: allow. Added in: 1.46.0.

Message: unnested or-patterns, e.g., `Foo(Bar) | Foo(Baz) instead of `Foo(Bar | Baz)\`

## What it does

Checks for unnested or-patterns, e.g., `Some(0) | Some(2)` and
suggests replacing the pattern with a nested one, `Some(0 | 2)`.

Another way to think of this is that it rewrites patterns in
*disjunctive normal form (DNF)* into *conjunctive normal form (CNF)*.

## Why is this bad?

In the example above, `Some` is repeated, which unnecessarily complicates the pattern.

## Example

```rust,no_run
fn main() {
    if let Some(0) | Some(2) = Some(0) {}
}
```

Use instead:

```rust,no_run
fn main() {
    if let Some(0 | 2) = Some(0) {}
}
```

## Configuration

- [`msrv`](../../configuration/lint-configuration/msrv.md) (default: `current version`)

Source: [`unnested_or_patterns.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/unnested_or_patterns.rs#L21).
