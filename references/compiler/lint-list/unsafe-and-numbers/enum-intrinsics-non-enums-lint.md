# `enum_intrinsics_non_enums` lint (deny by default)

The `enum_intrinsics_non_enums` lint detects calls to
intrinsic functions that require an enum ([`core::mem::discriminant`](../../../core/mem/discriminant-function.md),
[`core::mem::variant_count`](../../../core/mem/variant-count-function.md)), but are called with a non-enum type.

## Example

```rust,compile_fail
#![deny(enum_intrinsics_non_enums)]
core::mem::discriminant::<i32>(&123);
```

This will produce:

```text
error: the return value of `mem::discriminant` is unspecified when called with a non-enum type
 --> lint_example.rs:3:1
  |
3 | core::mem::discriminant::<i32>(&123);
  | ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  |
note: the argument to `discriminant` should be a reference to an enum, but it was passed a reference to a `i32`, which is not an enum
 --> lint_example.rs:3:32
  |
3 | core::mem::discriminant::<i32>(&123);
  |                                ^^^^
note: the lint level is defined here
 --> lint_example.rs:1:9
  |
1 | #![deny(enum_intrinsics_non_enums)]
  |         ^^^^^^^^^^^^^^^^^^^^^^^^^
```

## Explanation

In order to accept any enum, the `mem::discriminant` and
`mem::variant_count` functions are generic over a type `T`.
This makes it technically possible for `T` to be a non-enum,
in which case the return value is unspecified.

This lint prevents such incorrect usage of these functions.

Source: [`deny-by-default`](https://doc.rust-lang.org/1.100.1/rustc/lints/listing/deny-by-default.html#enum-intrinsics-non-enums).
