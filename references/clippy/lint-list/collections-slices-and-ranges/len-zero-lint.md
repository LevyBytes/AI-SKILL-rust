# `clippy::len_zero` (style)

Group: `clippy::style`. Default level: warn. Added in: pre 1.29.0.

Message: checking `.len() == 0` or `.len() > 0` (or similar) when `.is_empty()` could be used instead

## What it does

Checks for getting the length of something via `.len()`
just to compare to zero, and suggests using `.is_empty()` where applicable.

## Why is this bad?

Some structures can answer `.is_empty()` much faster
than calculating their length. So it is good to get into the habit of using
`.is_empty()`, and having it is cheap.
Besides, it makes the intent clearer than a manual comparison in some contexts.

## Example

```rust,ignore
if x.len() == 0 {
    ..
}
if y.len() != 0 {
    ..
}
```

instead use

```rust,ignore
if x.is_empty() {
    ..
}
if !y.is_empty() {
    ..
}
```

## Configuration

- [`msrv`](../../configuration/lint-configuration/msrv.md) (default: `current version`)

Source: [`len_zero.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/len_zero.rs#L55).
