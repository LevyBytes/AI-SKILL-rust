# `clippy::wildcard_enum_match_arm` (restriction)

Group: `clippy::restriction`. Default level: allow. Added in: 1.34.0.

Message: a wildcard enum match arm using `_`

## What it does

Checks for wildcard enum matches using `_`.

## Why restrict this?

New enum variants added by library updates can be missed.

## Known problems

Suggested replacements may be incorrect if guards exhaustively cover some
variants, and also may not use correct path to enum if it's not present in the current scope.

## Example

```rust,no_run
# enum Foo { A(usize), B(usize) }
# let x = Foo::B(1);
match x {
    Foo::A(_) => {},
    _ => {},
}
```

Use instead:

```rust,no_run
# enum Foo { A(usize), B(usize) }
# let x = Foo::B(1);
match x {
    Foo::A(_) => {},
    Foo::B(_) => {},
}
```

Source: [`matches/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/matches/mod.rs#L942).
