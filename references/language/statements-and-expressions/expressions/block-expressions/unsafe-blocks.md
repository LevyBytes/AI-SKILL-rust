# `unsafe` blocks

r[expr.block.unsafe]

r[expr.block.unsafe.syntax]

```grammar,expressions
UnsafeBlockExpression -> `unsafe` BlockExpression
```

r[expr.block.unsafe.intro]
_See [`unsafe` blocks](../../../unsafety/the-unsafe-keyword.md#unsafe-blocks-unsafe-) for more information on when to use `unsafe`_.

A block of code can be prefixed with the `unsafe` keyword to permit [unsafe operations](../../../unsafety/unsafe-operations.md). Examples:

```rust
unsafe {
    let b = [13u8, 17u8];
    let a = &b[0] as *const u8;
    assert_eq!(*a, 13);
    assert_eq!(*a.offset(1), 17);
}

# unsafe fn an_unsafe_fn() -> i32 { 10 }
let a = unsafe { an_unsafe_fn() };
```

Source: [`block-expr`](https://doc.rust-lang.org/1.100.1/reference/expressions/block-expr.html#unsafe-blocks).
