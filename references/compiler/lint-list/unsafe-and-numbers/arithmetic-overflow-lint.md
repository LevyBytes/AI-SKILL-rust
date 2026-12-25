# `arithmetic_overflow` lint (deny by default)

The `arithmetic_overflow` lint detects that an arithmetic operation
will [overflow](../../../language/statements-and-expressions/expressions/operator-expressions/overflow.md#overflow).

## Example

```rust,compile_fail
1_i32 << 32;
```

This will produce:

```text
error: this arithmetic operation will overflow
 --> lint_example.rs:2:1
  |
2 | 1_i32 << 32;
  | ^^^^^^^^^^^ attempt to shift left by `32_i32`, which would overflow
  |
  = note: `#[deny(arithmetic_overflow)]` on by default
```

## Explanation

It is very likely a mistake to perform an arithmetic operation that
overflows its value. If the compiler is able to detect these kinds of
overflows at compile-time, it will trigger this lint. Consider
adjusting the expression to avoid overflow, or use a data type that
will not overflow.

Source: [`deny-by-default`](https://doc.rust-lang.org/1.100.1/rustc/lints/listing/deny-by-default.html#arithmetic-overflow).
