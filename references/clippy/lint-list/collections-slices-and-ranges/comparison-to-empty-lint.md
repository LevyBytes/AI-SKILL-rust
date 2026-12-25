# `clippy::comparison_to_empty` (style)

Group: `clippy::style`. Default level: warn. Added in: 1.49.0.

Message: checking `x == ""` or `x == []` (or similar) when `.is_empty()` could be used instead

## What it does

Checks for comparing to an empty slice such as `""` or `[]`,
and suggests using `.is_empty()` where applicable.

## Why is this bad?

Some structures can answer `.is_empty()` much faster
than checking for equality. So it is good to get into the habit of using
`.is_empty()`, and having it is cheap.
Besides, it makes the intent clearer than a manual comparison in some contexts.

## Example

```rust,ignore
if s == "" {
    ..
}

if arr == [] {
    ..
}
```

Use instead:

```rust,ignore
if s.is_empty() {
    ..
}

if arr.is_empty() {
    ..
}
```

Source: [`len_zero.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/len_zero.rs#L17).
