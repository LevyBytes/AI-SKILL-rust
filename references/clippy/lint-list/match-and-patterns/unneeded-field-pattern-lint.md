# `clippy::unneeded_field_pattern` (restriction)

Group: `clippy::restriction`. Default level: allow. Added in: pre 1.29.0.

Message: struct fields bound to a wildcard instead of using `..`

## What it does

Checks for structure field patterns bound to wildcards.

## Why restrict this?

Using `..` instead is shorter and leaves the focus on
the fields that are actually bound.

## Example

```rust,no_run
# struct Foo {
#     a: i32,
#     b: i32,
#     c: i32,
# }
let f = Foo { a: 0, b: 0, c: 0 };

match f {
    Foo { a: _, b: 0, .. } => {},
    Foo { a: _, b: _, c: _ } => {},
}
```

Use instead:

```rust,no_run
# struct Foo {
#     a: i32,
#     b: i32,
#     c: i32,
# }
let f = Foo { a: 0, b: 0, c: 0 };

match f {
    Foo { b: 0, .. } => {},
    Foo { .. } => {},
}
```

Source: [`misc_early/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/misc_early/mod.rs#L154).
