# Super macros: extended temporaries of `format_args!` and `pin!`

r[expr.super-macros]

r[expr.super-macros.intro]
Certain built-in macros may create [temporaries](place-and-value-expressions.md) whose [scopes](../../type-system/destructors/temporary-scopes-and-operands.md) may be [extended](../../type-system/destructors/temporary-lifetime-extension-and-promotion.md). These temporaries are *super temporaries* and these macros are *super macros*. [Invocations](../../macros/where-macros-can-be-invoked.md) of these macros are *super macro call expressions*. Arguments to these macros may be *super operands*.

> [!NOTE]
> When a super macro call expression is an [extending expression](../../type-system/destructors/extending-expressions-with-examples.md), its super operands are [extending expressions](../../type-system/destructors/extending-expressions-with-examples.md) and the [scopes](../../type-system/destructors/temporary-scopes-and-operands.md) of the super temporaries are [extended](../../type-system/destructors/temporary-lifetime-extension-and-promotion.md). See [destructors.scope.lifetime-extension.exprs](../../type-system/destructors/extending-expressions-with-examples.md).

## `format_args!`

r[expr.super-macros.format_args]

r[expr.super-macros.format_args.super-operands]
Except for the format string argument, all arguments passed to [`format_args!`](../../../core/macros/format-args-and-const-format-args.md) are *super operands*.

```rust,edition2024
# fn temp() -> String { String::from("") }
// Due to the call being an extending expression and the argument
// being a super operand, the inner block is an extending expression,
// so the scope of the temporary created in its trailing expression
// is extended.
let _ = format_args!("{}", { &temp() }); // OK
```

r[expr.super-macros.format_args.super-temporaries]
The super operands of [`format_args!`](../../../core/macros/format-args-and-const-format-args.md) are [implicitly borrowed](implicit-borrows-and-overloading-traits.md) and are therefore [place expression contexts](place-and-value-expressions.md). When a [value expression](place-and-value-expressions.md) is passed as an argument, it creates a *super temporary*.

```rust
# fn temp() -> String { String::from("") }
let x = format_args!("{}", temp());
x; // <-- The temporary is extended, allowing use here.
```

The expansion of a call to [`format_args!`](../../../core/macros/format-args-and-const-format-args.md) sometimes creates other internal *super temporaries*.

```rust,compile_fail,E0716
let x = {
    // This call creates an internal temporary.
    let x = format_args!("{:?}", 0);
    x // <-- The temporary is extended, allowing its use here.
}; // <-- The temporary is dropped here.
x; // ERROR
```

```rust
// This call doesn't create an internal temporary.
let x = { let x = format_args!("{}", 0); x };
x; // OK
```

> [!NOTE]
> The details of when [`format_args!`](../../../core/macros/format-args-and-const-format-args.md) does or does not create internal temporaries are currently unspecified.

## `pin!`

r[expr.super-macros.pin]

r[expr.super-macros.pin.super-operands]
The argument to [`pin!`](../../../core/pin/pin-macro.md) is a *super operand*.

```rust,edition2024
# use core::pin::pin;
# fn temp() {}
// As above for `format_args!`.
let _ = pin!({ &temp() }); // OK
```

r[expr.super-macros.pin.super-temporaries]
The argument to [`pin!`](../../../core/pin/pin-macro.md) is a [value expression context](place-and-value-expressions.md) and creates a *super temporary*.

```rust
# use core::pin::pin;
# fn temp() {}
// The argument is evaluated into a super temporary.
let x = pin!(temp());
// The temporary is extended, allowing its use here.
x; // OK
```

Source: [`expressions`](https://doc.rust-lang.org/1.100.1/reference/expressions.html#super-macros).
