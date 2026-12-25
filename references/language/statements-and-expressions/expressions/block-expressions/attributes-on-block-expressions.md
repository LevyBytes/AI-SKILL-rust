# Attributes on block expressions

r[expr.block.attributes]

r[expr.block.attributes.inner-attributes]
[Inner attributes](../../../attributes/attributes.md) are allowed directly after the opening brace of a block expression in the following situations:

* [Function](../../../items/functions/functions.md) and [method](../../../items/associated-items/methods-and-the-type-of-self.md) bodies.
* Loop bodies ([`loop`](../loop-expressions/loops-and-infinite-loops.md#infinite-loops), [`while`](../loop-expressions/predicate-loops-and-condition-chains.md#predicate-loops), and [`for`](../loop-expressions/iterator-loops.md)).
* Block expressions used as a [statement](../../statements/statements.md).
* Block expressions as elements of [array expressions](../array-expressions.md), [tuple expressions](../tuple-and-tuple-indexing-expressions.md), [call expressions](../call-expressions.md), and tuple-style [struct](../struct-expressions.md) expressions.
* A block expression as the tail expression of another block expression.

r[expr.block.attributes.valid]
The attributes that have meaning on a block expression are [`cfg`](../../../conditional-compilation/configuration-predicates.md) and [the lint check attributes](../../../attributes/diagnostics/lint-levels-allow-expect-warn-deny-forbid.md#lint-check-attributes).

For example, this function returns `true` on unix platforms and `false` on other platforms.

```rust
fn is_unix_platform() -> bool {
    #[cfg(unix)] { true }
    #[cfg(not(unix))] { false }
}
```

Source: [`block-expr`](https://doc.rust-lang.org/1.100.1/reference/expressions/block-expr.html#attributes-on-block-expressions).
