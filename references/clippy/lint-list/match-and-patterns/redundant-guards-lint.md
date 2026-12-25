# `clippy::redundant_guards` (complexity)

Group: `clippy::complexity`. Default level: warn. Added in: 1.73.0.

Message: checks for unnecessary guards in match expressions

## What it does

Checks for unnecessary guards in match expressions.

## Why is this bad?

It's more complex and much less readable. Making it part of the pattern can improve
exhaustiveness checking as well.

## Example

```rust,ignore
match x {
    Some(x) if matches!(x, Some(1)) => ..,
    Some(x) if x == Some(2) => ..,
    _ => todo!(),
}
```

Use instead:

```rust,ignore
match x {
    Some(Some(1)) => ..,
    Some(Some(2)) => ..,
    _ => todo!(),
}
```

Source: [`matches/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/matches/mod.rs#L634).
