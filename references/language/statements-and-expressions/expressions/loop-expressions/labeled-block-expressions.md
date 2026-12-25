# Loops and other breakable expressions: labeled block expressions

r[expr.loop.block-labels]

r[expr.loop.block-labels.syntax]

```grammar,expressions
LabelBlockExpression -> BlockExpression
```

r[expr.loop.block-labels.intro]
Labeled block expressions are exactly like block expressions, except that they allow using `break` expressions within the block.

r[expr.loop.block-labels.break]
Unlike loops, `break` expressions within a labeled block expression *must* have a label (i.e. the label is not optional).

r[expr.loop.block-labels.label-required]
Similarly, labeled block expressions *must* begin with a label.

```rust
# fn do_thing() {}
# fn condition_not_met() -> bool { true }
# fn do_next_thing() {}
# fn do_last_thing() {}
let result = 'block: {
    do_thing();
    if condition_not_met() {
        break 'block 1;
    }
    do_next_thing();
    if condition_not_met() {
        break 'block 2;
    }
    do_last_thing();
    3
};
```

r[expr.loop.block-labels.type]
The type of a labeled block expression is the [least upper bound](../../../type-system/type-coercions/least-upper-bound-coercions.md) of all of the break operands and the final operand. If the final operand is omitted, the type of the final operand defaults to the [unit type](../../../type-system/types/tuple-types.md), unless the block [diverges](../block-expressions/diverging-blocks-and-block-value-contexts.md), in which case it is the [never type](../../../type-system/types/never-type.md).

> [!EXAMPLE]
> ```rust
> fn example(condition: bool) {
>     let s = String::from("owned");
>
>     let _: &str = 'block: {
>         if condition {
>             break 'block &s;  // &String coerced to &str via Deref
>         }
>         break 'block "literal";  // &'static str coerced to &str
>     };
> }
> ```

Source: [`loop-expr`](https://doc.rust-lang.org/1.100.1/reference/expressions/loop-expr.html#labeled-block-expressions).
