# `clippy::rest_pat_in_fully_bound_structs` (restriction)

Group: `clippy::restriction`. Default level: allow. Added in: 1.43.0.

Message: a match on a struct that binds all fields but still uses the wildcard pattern

## What it does

Checks for unnecessary '..' pattern binding on struct when all fields are explicitly matched.

## Why restrict this?

Correctness and readability. It's like having a wildcard pattern after
matching all enum variants explicitly.

## Example

```rust,no_run
# struct A { a: i32 }
let a = A { a: 5 };

match a {
    A { a: 5, .. } => {},
    _ => {},
}
```

Use instead:

```rust,no_run
# struct A { a: i32 }
# let a = A { a: 5 };
match a {
    A { a: 5 } => {},
    _ => {},
}
```

Source: [`matches/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/matches/mod.rs#L728).
