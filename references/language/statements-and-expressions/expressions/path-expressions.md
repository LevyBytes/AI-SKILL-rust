# Path expressions

r[expr.path]

r[expr.path.syntax]

```grammar,expressions
PathExpression ->
      PathInExpression
    | QualifiedPathInExpression
```

r[expr.path.intro]
A [path](../../names/paths/simple-paths.md) used as an expression context denotes either a local variable or an item.

r[expr.path.place]
Path expressions that resolve to local or static variables are [place expressions](place-and-value-expressions.md#place-expressions-and-value-expressions); other paths are [value expressions](place-and-value-expressions.md#place-expressions-and-value-expressions).

r[expr.path.safety]
Using a [`static mut`](../../items/static-items/mutable-statics.md) variable requires an [`unsafe` block](block-expressions/unsafe-blocks.md#unsafe-blocks).

```rust
# mod globals {
#     pub static STATIC_VAR: i32 = 5;
#     pub static mut STATIC_MUT_VAR: i32 = 7;
# }
# let local_var = 3;
local_var;
globals::STATIC_VAR;
unsafe { globals::STATIC_MUT_VAR };
let some_constructor = Some::<i32>;
let push_integer = Vec::<i32>::push;
let slice_reverse = <[i32]>::reverse;
```

r[expr.path.const]
Evaluation of associated constants is handled the same way as [`const` blocks](block-expressions/const-blocks.md#const-blocks).

Source: [`path-expr`](https://doc.rust-lang.org/1.100.1/reference/expressions/path-expr.html).
