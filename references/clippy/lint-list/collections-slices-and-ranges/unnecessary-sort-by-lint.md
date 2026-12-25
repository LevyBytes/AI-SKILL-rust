# `clippy::unnecessary_sort_by` (complexity)

Group: `clippy::complexity`. Default level: warn. Added in: 1.46.0.

Message: Use of `Vec::sort_by` when `Vec::sort_by_key` or `Vec::sort` would be clearer

## What it does

Checks for usage of `Vec::sort_by` passing in a closure
which compares the two arguments, either directly or indirectly.

## Why is this bad?

It is more clear to use `Vec::sort_by_key` (or `Vec::sort` if
possible) than to use `Vec::sort_by` and a more complicated
closure.

## Known problems

If the suggested `Vec::sort_by_key` uses Reverse and it isn't already
imported by a use statement, then it will need to be added manually.

## Example

```rust,no_run
# struct A;
# impl A { fn foo(&self) {} }
# let mut vec: Vec<A> = Vec::new();
vec.sort_by(|a, b| a.foo().cmp(&b.foo()));
```

Use instead:

```rust,no_run
# struct A;
# impl A { fn foo(&self) {} }
# let mut vec: Vec<A> = Vec::new();
vec.sort_by_key(|a| a.foo());
```

Source: [`methods/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/methods/mod.rs#L4620).
