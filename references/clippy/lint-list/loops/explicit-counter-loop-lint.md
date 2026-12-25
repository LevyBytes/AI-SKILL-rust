# `clippy::explicit_counter_loop` (complexity)

Group: `clippy::complexity`. Default level: warn. Added in: pre 1.29.0.

Message: for-looping with an explicit counter when `_.enumerate()` would do

## What it does

Checks `for` loops over slices with an explicit counter
and suggests the use of `.enumerate()`.

## Why is this bad?

Using `.enumerate()` makes the intent more clear,
declutters the code and may be faster in some instances.

## Example

```rust,no_run
# let v = vec![1];
# fn bar(bar: usize, baz: usize) {}
let mut i = 0;
for item in &v {
    bar(i, *item);
    i += 1;
}
```

Use instead:

```rust,no_run
# let v = vec![1];
# fn bar(bar: usize, baz: usize) {}
for (i, item) in v.iter().enumerate() { bar(i, *item); }
```

Source: [`loops/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/loops/mod.rs#L115).
