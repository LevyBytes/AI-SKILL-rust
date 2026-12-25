# Array and array index expressions: array expressions

## Array and array index expressions

r[expr.array]

## Array expressions

r[expr.array.syntax]

```grammar,expressions
ArrayExpression -> `[` ArrayElements? `]`

ArrayElements ->
      Expression ( `,` Expression )* `,`?
    | Expression `;` Expression
```

r[expr.array.constructor]
*Array expressions* construct [arrays](../../type-system/types/array-types.md). Array expressions come in two forms.

r[expr.array.array]
The first form lists out every value in the array.

r[expr.array.array-syntax]
The syntax for this form is a comma-separated list of expressions of uniform type enclosed in square brackets.

r[expr.array.array-behavior]
This produces an array containing each of these values in the order they are written.

r[expr.array.repeat]
The syntax for the second form is two expressions separated by a semicolon (`;`) enclosed in square brackets.

r[expr.array.repeat-operand]
The expression before the `;` is called the *repeat operand*.

r[expr.array.length-operand]
The expression after the `;` is called the *length operand*.

r[expr.array.length-restriction]
The length operand must either be an [inferred const](../../items/generic-parameters/const-arguments-braces-and-inference.md) or be a [constant expression](../../constant-evaluation/constant-expressions.md#constant-expressions) of type `usize` (e.g. a [literal](../../lexical-structure/literals/character-and-string-forms.md#literals) or a [constant item](../../items/constant-items/constant-items.md)).

```rust
const C: usize = 1;
let _: [u8; C] = [0; 1]; // Literal.
let _: [u8; C] = [0; C]; // Constant item.
let _: [u8; C] = [0; _]; // Inferred const.
let _: [u8; C] = [0; (((_)))]; // Inferred const.
```

> [!NOTE]
> In an array expression, an [inferred const](../../items/generic-parameters/const-arguments-braces-and-inference.md) is parsed as an [expression](expressions.md) but then semantically treated as a separate kind of [const generic argument](../../items/generic-parameters/const-generic-parameters-and-allowed-types.md).

r[expr.array.repeat-behavior]
An array expression of this form creates an array with the length of the value of the length operand with each element being a copy of the repeat operand. That is, `[a; b]` creates an array containing `b` copies of the value of `a`.

r[expr.array.repeat-copy]
If the length operand has a value greater than 1 then this requires the repeat operand to have a type that implements [`Copy`](../../special-types-and-traits/operators-drop-copy-clone-and-termination.md#copy), to be a [const block expression](block-expressions/const-blocks.md), or to be a [path](path-expressions.md) to a constant item.

r[expr.array.repeat-const-item]
When the repeat operand is a const block or a path to a constant item, it is evaluated the number of times specified in the length operand.

r[expr.array.repeat-evaluation-zero]
If that value is `0`, then the const block or constant item is not evaluated at all.

r[expr.array.repeat-non-const]
For expressions that are neither a const block nor a path to a constant item, it is evaluated exactly once, and then the result is copied the length operand's value times.

```rust
[1, 2, 3, 4];
["a", "b", "c", "d"];
[0; 128];              // array with 128 zeros
[0u8, 0u8, 0u8, 0u8,];
[[1, 0, 0], [0, 1, 0], [0, 0, 1]]; // 2D array
const EMPTY: Vec<i32> = Vec::new();
[EMPTY; 2];
```

Source: [`array-expr`](https://doc.rust-lang.org/1.100.1/reference/expressions/array-expr.html).
