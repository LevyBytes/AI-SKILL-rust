# `clippy::match_wildcard_for_single_variants` (pedantic)

Group: `clippy::pedantic`. Default level: allow. Added in: 1.45.0.

Message: a wildcard enum match for a single variant

## What it does

Checks for wildcard enum matches for a single variant.

## Why is this bad?

New enum variants added by library updates can be missed.

## Known problems

Suggested replacements may not use correct path to enum
if it's not present in the current scope.

## Example

```rust,no_run
# enum Foo { A, B, C }
# let x = Foo::B;
match x {
    Foo::A => {},
    Foo::B => {},
    _ => {},
}
```

Use instead:

```rust,no_run
# enum Foo { A, B, C }
# let x = Foo::B;
match x {
    Foo::A => {},
    Foo::B => {},
    Foo::C => {},
}
```

Source: [`matches/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/matches/mod.rs#L553).
