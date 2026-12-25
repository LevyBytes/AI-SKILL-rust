# Divergence and the fallback to `!`

r[divergence]

r[divergence.intro]
A *diverging expression* is an expression that never completes normal execution.

```rust
fn diverges() -> ! {
    panic!("This function never returns!");
}

fn example() {
    let x: i32 = diverges(); // This line never completes.
    println!("This is never printed: {x}");
}
```

See the following rules for specific expression divergence behavior:

- [expr.block.diverging](../statements-and-expressions/expressions/block-expressions/diverging-blocks-and-block-value-contexts.md) --- Block expressions.
- [expr.if.diverging](../statements-and-expressions/expressions/if-expressions/the-type-of-an-if-expression-and-divergence.md) --- `if` expressions.
- [expr.loop.block-labels.type](../statements-and-expressions/expressions/loop-expressions/labeled-block-expressions.md) --- Labeled block expressions with `break`.
- [expr.loop.break-value.diverging](../statements-and-expressions/expressions/loop-expressions/break-and-loop-values.md) --- `loop` expressions with `break`.
- [expr.loop.break.diverging](../statements-and-expressions/expressions/loop-expressions/break-expressions.md) --- `break` expressions.
- [expr.loop.continue.diverging](../statements-and-expressions/expressions/loop-expressions/continue-expressions.md) --- `continue` expressions.
- [expr.loop.infinite.diverging](../statements-and-expressions/expressions/loop-expressions/loops-and-infinite-loops.md) --- Infinite `loop` expressions.
- [expr.match.diverging](../statements-and-expressions/expressions/match-expressions/arm-bindings-type-and-divergence.md) --- `match` expressions.
- [expr.match.empty](../statements-and-expressions/expressions/match-expressions/arm-bindings-type-and-divergence.md) --- Empty `match` expressions.
- [expr.return.diverging](../statements-and-expressions/expressions/return-expressions.md) --- `return` expressions.

> [!NOTE]
> The [`panic!`](../../std/macros/panic-macro.md) macro and related panic-generating macros like [`unreachable!`](../../core/macros/unreachable-macro.md) also have the type [`!`](types/never-type.md) and are diverging.

r[divergence.never]
Any expression of type [`!`](types/never-type.md) is a diverging expression. However, diverging expressions are not limited to type [`!`](types/never-type.md); expressions of other types may also diverge (e.g., `Some(loop {})` has type `Option<!>`).

> [!NOTE]
> Though `!` is considered an uninhabited type, a type being uninhabited is not sufficient for it to diverge.
>
> ```rust,compile_fail,E0308
> enum Empty {}
> fn make_never() -> ! {loop{}}
> fn make_empty() -> Empty {loop{}}
>
> fn diverging() -> ! {
>     // This has a type of `!`.
>     // So, the entire function is considered diverging.
>     make_never();
>     // OK: The type of the body is `!` which matches the return type.
> }
> fn not_diverging() -> ! {
>     // This type is uninhabited.
>     // However, the entire function is not considered diverging.
>     make_empty();
>     // ERROR: The type of the body is `()` but expected type `!`.
> }
> ```

> [!NOTE]
> Divergence can propagate to the surrounding block. See [expr.block.diverging](../statements-and-expressions/expressions/block-expressions/diverging-blocks-and-block-value-contexts.md).

## Fallback

r[divergence.fallback]

If a type to be inferred is only unified with diverging expressions, then that type will be inferred to be [`!`](types/never-type.md).

> [!EXAMPLE]
> ```rust,compile_fail,E0277
> fn foo() -> i32 { 22 }
> match foo() {
>     // ERROR: The trait bound `!: Default` is not satisfied.
>     4 => Default::default(),
>     _ => return,
> };
> ```

> [!NOTE]
> Importantly, type unification may happen *structurally*, so the fallback `!` may be part of a larger type. The following compiles:
>
> ```rust
> fn foo() -> i32 { 22 }
> // This has the type `Option<!>`, not `!`
> match foo() {
>     4 => Default::default(),
>     _ => Some(return),
> };
> ```

Source: [`divergence`](https://doc.rust-lang.org/1.100.1/reference/divergence.html).
