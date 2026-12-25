# Block expressions: evaluation, value and labeled blocks

r[expr.block]

r[expr.block.syntax]

```grammar,expressions
BlockExpression ->
    `{`
        InnerAttribute*
        Statements?
    `}`

BlockExpressionNoInnerAttributes ->
    `{`
        Statements?
    `}`

Statements ->
      Statement+
    | Statement+ ExpressionWithoutBlock
    | ExpressionWithoutBlock
```

r[expr.block.intro]
A *block expression*, or *block*, is a control flow expression and anonymous namespace scope for items and variable declarations.

r[expr.block.sequential-evaluation]
As a control flow expression, a block sequentially executes its component non-item declaration statements and then its final optional expression.

r[expr.block.namespace]
As an anonymous namespace scope, item declarations are only in scope inside the block itself and variables declared by `let` statements are in scope from the next statement until the end of the block. See the [scopes](../../../names/scopes/item-scopes.md) chapter for more details.

r[expr.block.inner-attributes]
The syntax for a block is `{`, then any [inner attributes](../../../attributes/attributes.md), then any number of [statements](../../statements/statements.md), then an optional expression, called the final operand, and finally a `}`.

r[expr.block.statements]
Statements are usually required to be followed by a semicolon, with two exceptions:

1. Item declaration statements do not need to be followed by a semicolon.
2. Expression statements usually require a following semicolon except if its outer expression is a flow control expression.

r[expr.block.null-statement]
Furthermore, extra semicolons between statements are allowed, but these semicolons do not affect semantics.

r[expr.block.evaluation]
When evaluating a block expression, each statement, except for item declaration statements, is executed sequentially.

r[expr.block.result]
Then the final operand is executed, if given.

r[expr.block.value-trailing-expr]
When a block contains a final operand, the block has the type and value of that final operand.

```rust
let x: u8 = { 0u8 }; // `0u8` is the final operand.
assert_eq!(x, 0);
let x: u8 = { (); 0u8 }; // As above.
assert_eq!(x, 0);
```

r[expr.block.value-no-trailing-expr]
When a block does not contain a final operand and the block does not diverge, the block has [unit type](../../../type-system/types/tuple-types.md) and [unit value](../../../type-system/types/tuple-types.md).

```rust
let x: () = {}; // Has no final operand.
assert_eq!(x, ());
let x: () = { 0u8; }; // As above.
assert_eq!(x, ());
```

r[expr.block.value-diverges-no-trailing-expr]
When a block does not contain a final operand and the block [diverges](diverging-blocks-and-block-value-contexts.md), the block has the [never type](../../../type-system/types/never-type.md) and has no final value (because its type is [uninhabited](../../../appendices/glossary/values-size-alignment-arrays-and-initialization.md)).

```rust,no_run
fn f() -> ! { loop {}; } // Diverges and has no final operand.
//          ^^^^^^^^^^^^
// The body of a function is a block expression.
```

## Labeled block expressions

r[expr.block.label]

Labeled block expressions are documented in the [Loops and other breakable expressions](../loop-expressions/labeled-block-expressions.md) section.

Source: [`block-expr`](https://doc.rust-lang.org/1.100.1/reference/expressions/block-expr.html).
