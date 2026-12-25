# `clippy::collection_is_never_read` (nursery)

Group: `clippy::nursery`. Default level: allow. Added in: 1.70.0.

Message: a collection is never queried

## What it does

Checks for collections that are never queried.

## Why is this bad?

Putting effort into constructing a collection but then never querying it might indicate that
the author forgot to do whatever they intended to do with the collection. Example: Clone
a vector, sort it for iteration, but then mistakenly iterate the original vector
instead.

## Example

```rust,no_run
# let samples = vec![3, 1, 2];
let mut sorted_samples = samples.clone();
sorted_samples.sort();
for sample in &samples { // Oops, meant to use `sorted_samples`.
    println!("{sample}");
}
```

Use instead:

```rust,no_run
# let samples = vec![3, 1, 2];
let mut sorted_samples = samples.clone();
sorted_samples.sort();
for sample in &sorted_samples {
    println!("{sample}");
}
```

Source: [`collection_is_never_read.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/collection_is_never_read.rs#L10).
