# Array and slice indexing expressions

r[expr.array.index]

r[expr.array.index.syntax]

```grammar,expressions
IndexExpression -> Expression `[` Expression `]`
```

r[expr.array.index.array]
[Array](../../type-system/types/array-types.md) and [slice](../../type-system/types/slice-types.md)-typed values can be indexed by writing a square-bracket-enclosed expression of type `usize` (the index) after them. When the array is mutable, the resulting [memory location](place-and-value-expressions.md#place-expressions-and-value-expressions) can be assigned to.

r[expr.array.index.trait]
For other types an index expression `a[b]` is equivalent to `*std::ops::Index::index(&a, b)`, or `*std::ops::IndexMut::index_mut(&mut a, b)` in a mutable place expression context, except that when the index expression undergoes [temporary lifetime extension](../../type-system/destructors/temporary-lifetime-extension-and-promotion.md), the indexed expression `a` also has its [temporary scope](../../type-system/destructors/temporary-scopes-and-operands.md) extended. Just as with methods, Rust will also insert dereference operations on `a` repeatedly to find an implementation.

```rust
// The temporary holding the result of `vec![()]` is extended to
// live to the end of the block, so `x` may be used in subsequent
// statements.
let x = &vec![()][0];
# x;
```

```rust,compile_fail,E0716
// The temporary holding the result of `vec![()]` is dropped at the
// end of the statement, so it's an error to use `y` after.
let y = &*std::ops::Index::index(&vec![()], 0); // ERROR
# y;
```

r[expr.array.index.zero-index]
Indices are zero-based for arrays and slices.

r[expr.array.index.const]
Array access is a [constant expression](../../constant-evaluation/constant-expressions.md#constant-expressions), so bounds can be checked at compile-time with a constant index value. Otherwise a check will be performed at run-time that will put the thread in a [_panicked state_](../../panic/panic-and-panic-strategy.md) if it fails.

```rust,should_panic
// lint is deny by default.
#![warn(unconditional_panic)]

([1, 2, 3, 4])[2];        // Evaluates to 3

let b = [[1, 0, 0], [0, 1, 0], [0, 0, 1]];
b[1][2];                  // multidimensional array indexing

let x = (["a", "b"])[10]; // warning: index out of bounds

let n = 10;
let y = (["a", "b"])[n];  // panics

let arr = ["a", "b"];
arr[10];                  // warning: index out of bounds
```

r[expr.array.index.trait-impl]
The array index expression can be implemented for types other than arrays and slices by implementing the [Index](../../../core/ops/index-trait.md) and [IndexMut](../../../core/ops/index-mut-trait.md) traits.

Source: [`array-expr`](https://doc.rust-lang.org/1.100.1/reference/expressions/array-expr.html#array-and-slice-indexing-expressions).
