# `clippy::block_scrutinee` (suspicious)

Group: `clippy::suspicious`. Default level: warn. Added in: 1.98.0.

Message: warns when the scrutinee is wrapped in a block in older editions

## What it does

Warns when a match, if let, or while let scrutinee is wrapped in a block.
This lint only triggers on the 2021 edition and older.

## Why is this bad?

It is unusual to write `{ expr }` when you could just have written
`expr`, and it is unlikely that anyone would write that for any reason
other than wanting temporaries in `expr` to be dropped before executing
the body of the `match`/`if let`/`while` statement. However, prior to
the 2024 edition, wrapping the scrutinee in a block did not drop
temporaries before the body executes.

## Example

```rust,ignore
if let Some(x) = { my_function() } { .. }
```

Source: [`block_scrutinee.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/block_scrutinee.rs#L8).
