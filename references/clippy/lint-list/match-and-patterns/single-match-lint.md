# `clippy::single_match` (style)

Group: `clippy::style`. Default level: warn. Added in: pre 1.29.0.

Message: a `match` statement with a single nontrivial arm (i.e., where the other arm is `_ => {}`) instead of `if let`

## What it does

Checks for matches with a single arm where an `if let`
will usually suffice.

This intentionally does not lint if there are comments
inside of the other arm, so as to allow the user to document
why having another explicit pattern with an empty body is necessary,
or because the comments need to be preserved for other reasons.

## Why is this bad?

Just readability – `if let` nests less than a `match`.

## Example

```rust,no_run
# fn bar(stool: &str) {}
# let x = Some("abc");
match x {
    Some(ref foo) => bar(foo),
    _ => (),
}
```

Use instead:

```rust,no_run
# fn bar(stool: &str) {}
# let x = Some("abc");
if let Some(ref foo) = x {
    bar(foo);
}
```

Source: [`matches/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/matches/mod.rs#L828).
