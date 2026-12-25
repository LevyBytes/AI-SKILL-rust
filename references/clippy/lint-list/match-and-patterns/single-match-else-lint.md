# `clippy::single_match_else` (pedantic)

Group: `clippy::pedantic`. Default level: allow. Added in: pre 1.29.0.

Message: a `match` statement with two arms where the second arm's pattern is a placeholder instead of a specific match pattern

## What it does

Checks for matches with two arms where an `if let else` will
usually suffice.

## Why is this bad?

Just readability – `if let` nests less than a `match`.

## Known problems

Personal style preferences may differ.

## Example

Using `match`:

```rust,no_run
# fn bar(foo: &usize) {}
# let other_ref: usize = 1;
# let x: Option<&usize> = Some(&1);
match x {
    Some(ref foo) => bar(foo),
    _ => bar(&other_ref),
}
```

Using `if let` with `else`:

```rust,no_run
# fn bar(foo: &usize) {}
# let other_ref: usize = 1;
# let x: Option<&usize> = Some(&1);
if let Some(ref foo) = x {
    bar(foo);
} else {
    bar(&other_ref);
}
```

Source: [`matches/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/matches/mod.rs#L865).
