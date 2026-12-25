# `clippy::match_single_binding` (complexity)

Group: `clippy::complexity`. Default level: warn. Added in: 1.43.0.

Message: a match with a single binding instead of using `let` statement

## What it does

Checks for useless match that binds to only one value.

## Why is this bad?

Readability and needless complexity.

## Known problems

 Suggested replacements may be incorrect when `match`
is actually binding temporary value, bringing a 'dropped while borrowed' error.

## Example

```rust,no_run
# let a = 1;
# let b = 2;
match (a, b) {
    (c, d) => {
        // useless match
    }
}
```

Use instead:

```rust,no_run
# let a = 1;
# let b = 2;
let (c, d) = (a, b);
```

Source: [`matches/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/matches/mod.rs#L465).
