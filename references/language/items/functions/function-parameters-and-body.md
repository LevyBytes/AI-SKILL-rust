# Function parameters and function body

## Function parameters

r[items.fn.params]

r[items.fn.params.intro]
Function parameters are irrefutable [patterns](../../patterns/patterns.md), so any pattern that is valid in an else-less `let` binding is also valid as a parameter:

```rust
fn first((value, _): (i32, i32)) -> i32 { value }
```

r[items.fn.params.self-pat]
If the first parameter is a [SelfParam](functions.md), this indicates that the function is a [method](../associated-items/methods-and-the-type-of-self.md).

r[items.fn.params.self-restriction]
Functions with a self parameter may only appear as an [associated function](../associated-items/associated-functions-and-methods.md#associated-functions-and-methods) in a [trait](../traits/traits.md) or [implementation](../implementations/implementations.md).

r[items.fn.params.varargs]
A parameter with the `...` token indicates a [C-variadic function](c-variadic-parameter-list.md) and may only be used as the last parameter. In a function declaration in an [`extern` block](../external-blocks/external-blocks.md), the C-variadic parameter may have a pattern, such as `ap: ...`, and in a [C-variadic function](c-variadic-parameter-list.md) definition or C-variadic associated function declaration in a trait definition, the pattern is mandatory.

```rust
unsafe extern "C" {
    unsafe fn f1(...);
    unsafe fn f2(ap: ...);
}

unsafe extern "C" fn f3(ap: ...) {}

trait Tr {
    unsafe extern "C" fn f4(ap: ...);
}
```

```rust,compile_fail
unsafe extern "C" fn f(...) {} // ERROR: Missing pattern.
```

```rust,compile_fail
trait Tr {
    unsafe extern "C" fn f(...); // ERROR: Missing pattern.
}
```

## Function body

r[items.fn.body]

r[items.fn.body.intro]
The body block of a function is conceptually wrapped in another block that first binds the argument patterns and then `return`s the value of the function's body. This means that the tail expression of the block, if evaluated, ends up being returned to the caller. As usual, an explicit return expression within the body of the function will short-cut that implicit return, if reached.

For example, the function above behaves as if it was written as:

```rust,ignore
// argument_0 is the actual first argument passed from the caller
let (value, _) = argument_0;
return {
    value
};
```

r[items.fn.body.bodyless]
Functions without a body block are terminated with a semicolon. This form may only appear in a [trait](../traits/traits.md) or [external block](../external-blocks/external-blocks.md).

Source: [`functions`](https://doc.rust-lang.org/1.100.1/reference/items/functions.html#function-parameters).
