# `clippy::unwrap_or_default` (style)

Group: `clippy::style`. Default level: warn. Added in: 1.56.0.

Message: using `.unwrap_or`, etc. with an argument that constructs a default value

## What it does

Checks for usages of the following functions with an argument that constructs a default value
(e.g., `Default::default` or `String::new`):

- `unwrap_or`
- `unwrap_or_else`
- `or_insert`
- `or_insert_with`

## Why is this bad?

Readability. Using `unwrap_or_default` in place of `unwrap_or`/`unwrap_or_else`, or `or_default`
in place of `or_insert`/`or_insert_with`, is simpler and more concise.

## Known problems

In some cases, the argument of `unwrap_or`, etc. is needed for type inference. The lint uses a
heuristic to try to identify such cases. However, the heuristic can produce false negatives.

## Examples

```rust,no_run
# let x = Some(1);
# let mut map = std::collections::HashMap::<u64, String>::new();
x.unwrap_or(Default::default());
map.entry(42).or_insert_with(String::new);
```

Use instead:

```rust,no_run
# let x = Some(1);
# let mut map = std::collections::HashMap::<u64, String>::new();
x.unwrap_or_default();
map.entry(42).or_default();
```

## Past names

- `clippy::unwrap_or_else_default`

Source: [`methods/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/methods/mod.rs#L4713).
