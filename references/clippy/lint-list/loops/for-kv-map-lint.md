# `clippy::for_kv_map` (style)

Group: `clippy::style`. Default level: warn. Added in: pre 1.29.0.

Message: looping on a map using `iter` when `keys` or `values` would do

## What it does

Checks for iterating a map (`HashMap` or `BTreeMap`) and
ignoring either the keys or values.

## Why is this bad?

Readability. There are `keys` and `values` methods that
can be used to express that don't need the values or keys.

## Example

```rust,ignore
for (k, _) in &map {
    ..
}
```

could be replaced by

```rust,ignore
for k in map.keys() {
    ..
}
```

Source: [`loops/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/loops/mod.rs#L210).
