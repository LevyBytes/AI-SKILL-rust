# `clippy::redundant_type_annotations` (restriction)

Group: `clippy::restriction`. Default level: allow. Added in: 1.72.0.

Message: warns about needless / redundant type annotations.

## What it does

Warns about needless / redundant type annotations.

## Why restrict this?

Code without type annotations is shorter and in most cases
more idiomatic and easier to modify.

## Limitations

This lint doesn't support:

- Generics
- Refs returned from anything else than a `MethodCall`
- Complex types (tuples, arrays, etc...)
- `Path` to anything else than a primitive type.

## Example

```rust,no_run
let foo: String = String::new();
```

Use instead:

```rust,no_run
let foo = String::new();
```

Source: [`redundant_type_annotations.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/redundant_type_annotations.rs#L9).
