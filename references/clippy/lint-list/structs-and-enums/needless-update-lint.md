# `clippy::needless_update` (complexity)

Group: `clippy::complexity`. Default level: warn. Added in: pre 1.29.0.

Message: using `Foo { ..base }` when there are no missing fields

## What it does

Checks for needlessly including a base struct on update
when all fields are changed anyway.

This lint is not applied to structs marked with
[non_exhaustive](../../../language/attributes/declaring-non-exhaustive-types.md).

## Why is this bad?

This will cost resources (because the base has to be
somewhere), and make the code less readable.

## Example

```rust,no_run
# struct Point {
#     x: i32,
#     y: i32,
#     z: i32,
# }
# let zero_point = Point { x: 0, y: 0, z: 0 };
Point {
    x: 1,
    y: 1,
    z: 1,
    ..zero_point
};
```

Use instead:

```rust,ignore
Point {
    x: 1,
    y: 1,
    z: 1
};
```

Source: [`needless_update.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/needless_update.rs#L6).
