# `clippy::needless_range_loop` (style)

Group: `clippy::style`. Default level: warn. Added in: pre 1.29.0.

Message: for-looping over a range of indices where an iterator over items would do

## What it does

Checks for looping over the range of `0..len` of some
collection just to get the values by index.

## Why is this bad?

Just iterating the collection itself makes the intent
more clear and is probably faster because it eliminates
the bounds check that is done when indexing.

## Example

```rust,no_run
let vec = vec!['a', 'b', 'c'];
for i in 0..vec.len() {
    println!("{}", vec[i]);
}
```

Use instead:

```rust,no_run
let vec = vec!['a', 'b', 'c'];
for i in vec {
    println!("{}", i);
}
```

Source: [`loops/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/loops/mod.rs#L553).
