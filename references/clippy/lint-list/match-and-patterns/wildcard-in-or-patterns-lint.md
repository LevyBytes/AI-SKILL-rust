# `clippy::wildcard_in_or_patterns` (complexity)

Group: `clippy::complexity`. Default level: warn. Added in: 1.42.0.

Message: a wildcard pattern used with others patterns in same match arm

## What it does

Checks for wildcard pattern used with others patterns in same match arm.

## Why is this bad?

Wildcard pattern already covers any other pattern as it will match anyway.
It makes the code less readable, especially to spot wildcard pattern use in match arm.

## Example

```rust,no_run
# let s = "foo";
match s {
    "a" => {},
    "bar" | _ => {},
}
```

Use instead:

```rust,no_run
# let s = "foo";
match s {
    "a" => {},
    _ => {},
}
```

Source: [`matches/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/matches/mod.rs#L978).
