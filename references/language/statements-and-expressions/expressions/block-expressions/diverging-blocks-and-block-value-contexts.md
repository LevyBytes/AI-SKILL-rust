# Diverging blocks and block value contexts

> [!NOTE]
> Observe that a block having no final operand is distinct from having an explicit final operand with unit type.  E.g., even though this block diverges, the type of the block is [unit](../../../type-system/types/tuple-types.md) rather than [never](../../../type-system/types/never-type.md).
>
> ```rust,compile_fail,E0308
> fn f() -> ! { loop {}; () } // ERROR: Mismatched types.
> //          ^^^^^^^^^^^^^^^ This block has unit type.
> ```

> [!NOTE]
> As a control flow expression, if a block expression is the outer expression of an expression statement, the expected type is `()` unless it is followed immediately by a semicolon.

r[expr.block.diverging]
A block is considered to be [diverging](../../../type-system/divergence.md) if all reachable control flow paths contain a diverging expression, unless that expression is a [place expression](../place-and-value-expressions.md) that is not read from.

```rust,no_run
fn no_control_flow() -> ! {
    // There are no conditional statements, so this entire function body is diverging.
    loop {}
}

fn control_flow_diverging() -> ! {
    // All paths are diverging, so this entire function body is diverging.
    if true {
        loop {}
    } else {
        loop {}
    }
}

fn control_flow_not_diverging() -> () {
    // Some paths are not diverging, so this entire block is not diverging.
    if true {
        ()
    } else {
        loop {}
    }
}

fn diverging_place_read(x: !) -> ! {
    // A read of a place expression produces a diverging block.
    let _x = x;
}
```

```rust,compile_fail,E0308
fn diverging_place_not_read(x: !) -> ! {
    // Assignment to `_` means the place is not read.
    let _ = x;
} // ERROR: Mismatched types.
```

r[expr.block.value]
Blocks are always [value expressions](../place-and-value-expressions.md#place-expressions-and-value-expressions) and evaluate the last operand in value expression context.

> [!NOTE]
> This can be used to force moving a value if really needed. For example, the following example fails on the call to `consume_self` because the struct was moved out of `s` in the block expression.
>
> ```rust,compile_fail
> struct Struct;
>
> impl Struct {
>     fn consume_self(self) {}
>     fn borrow_self(&self) {}
> }
>
> fn move_by_block_expression() {
>     let s = Struct;
>
>     // Move the value out of `s` in the block expression.
>     (&{ s }).borrow_self();
>
>     // Fails to execute because `s` is moved out of.
>     s.consume_self();
> }
> ```

Source: [`block-expr`](https://doc.rust-lang.org/1.100.1/reference/expressions/block-expr.html).
