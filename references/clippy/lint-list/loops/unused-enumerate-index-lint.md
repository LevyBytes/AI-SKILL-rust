# `clippy::unused_enumerate_index` (style)

Group: `clippy::style`. Default level: warn. Added in: 1.75.0.

Message: using `.enumerate()` and immediately dropping the index

## What it does

Checks for uses of the `enumerate` method where the index is unused (`_`)

## Why is this bad?

The index from `.enumerate()` is immediately dropped.

## Example

```rust
let v = vec![1, 2, 3, 4];
for (_, x) in v.iter().enumerate() {
    println!("{x}");
}
```

Use instead:

```rust
let v = vec![1, 2, 3, 4];
for x in v.iter() {
    println!("{x}");
}
```

Source: [`loops/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/loops/mod.rs#L670).
