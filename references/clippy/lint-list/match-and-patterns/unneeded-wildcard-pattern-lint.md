# `clippy::unneeded_wildcard_pattern` (complexity)

Group: `clippy::complexity`. Default level: warn. Added in: 1.40.0.

Message: tuple and struct patterns with a wildcard pattern (`_`) is next to a rest pattern (`..`)

## What it does

Checks for tuple and struct patterns with a wildcard
pattern (`_`) is next to a rest pattern (`..`).

_NOTE_: While `_, ..` means there is at least one element left, `..`
means there are 0 or more elements left. This can make a difference
when refactoring, but shouldn't result in errors in the refactored code,
since the wildcard pattern isn't used anyway.

## Why is this bad?

The wildcard pattern is unneeded as the rest pattern
can match that element as well.

## Example

```rust,no_run
# struct TupleStruct(u32, u32, u32);
# let t = TupleStruct(1, 2, 3);
match t {
    TupleStruct(0, .., _) => (),
    _ => (),
}
```

Use instead:

```rust,no_run
# struct TupleStruct(u32, u32, u32);
# let t = TupleStruct(1, 2, 3);
match t {
    TupleStruct(0, ..) => (),
    _ => (),
}
```

Source: [`misc_early/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/misc_early/mod.rs#L197).
