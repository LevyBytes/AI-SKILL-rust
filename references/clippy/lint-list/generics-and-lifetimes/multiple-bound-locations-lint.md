# `clippy::multiple_bound_locations` (style)

Group: `clippy::style`. Default level: warn. Added in: 1.78.0.

Message: defining generic bounds in multiple locations

## What it does

Check if a generic is defined both in the bound predicate and in the `where` clause.

## Why is this bad?

It can be confusing for developers when seeing bounds for a generic in multiple places.

## Example

```rust,no_run
fn ty<F: std::fmt::Debug>(a: F)
where
    F: Sized,
{}
```

Use instead:

```rust,no_run
fn ty<F>(a: F)
where
    F: Sized + std::fmt::Debug,
{}
```

Source: [`multiple_bound_locations.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/multiple_bound_locations.rs#L10).
