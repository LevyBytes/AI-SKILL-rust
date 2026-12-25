# `clippy::inconsistent_struct_constructor` (pedantic)

Group: `clippy::pedantic`. Default level: allow. Added in: 1.52.0.

Message: the order of the field init is inconsistent with the order in the struct definition

## What it does

Checks for struct constructors where the order of the field
init in the constructor is inconsistent with the order in the
struct definition.

## Why is this bad?

Since the order of fields in a constructor doesn't affect the
resulted instance as the below example indicates,

```rust,no_run
#[derive(Debug, PartialEq, Eq)]
struct Foo {
    x: i32,
    y: i32,
}
let x = 1;
let y = 2;

// This assertion never fails:
assert_eq!(Foo { x, y }, Foo { y, x });
```

inconsistent order can be confusing and decreases readability and consistency.

## Example

```rust,no_run
struct Foo {
    x: i32,
    y: i32,
}
let x = 1;
let y = 2;

Foo { y, x };
```

Use instead:

```rust,no_run
# struct Foo {
#     x: i32,
#     y: i32,
# }
# let x = 1;
# let y = 2;
Foo { x, y };
```

## Configuration

- [`check-inconsistent-struct-field-initializers`](../../configuration/lint-configuration/code-style/initialization-and-let-else-options.md#check-inconsistent-struct-field-initializers): Whether to suggest reordering constructor fields when initializers are present. (default: `false`)

Source: [`inconsistent_struct_constructor.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/inconsistent_struct_constructor.rs#L13).
