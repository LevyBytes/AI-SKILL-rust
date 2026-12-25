# `clippy::unused_peekable` (nursery)

Group: `clippy::nursery`. Default level: allow. Added in: 1.65.0.

Message: creating a peekable iterator without using any of its methods

## What it does

Checks for the creation of a `peekable` iterator that is never `.peek()`ed

## Why is this bad?

Creating a peekable iterator without using any of its methods is likely a mistake,
or just a leftover after a refactor.

## Example

```rust,no_run
let collection = vec![1, 2, 3];
let iter = collection.iter().peekable();

for item in iter {
    // ...
}
```

Use instead:

```rust,no_run
let collection = vec![1, 2, 3];
let iter = collection.iter();

for item in iter {
    // ...
}
```

Source: [`unused_peekable.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/unused_peekable.rs#L12).
