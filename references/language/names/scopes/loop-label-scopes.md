# Loop label scopes

r[names.scopes.loop-label]

r[names.scopes.loop-label.scope]
[Loop labels](../../statements-and-expressions/expressions/loop-expressions/loop-labels.md#loop-labels) may be declared by a [loop expression](../../statements-and-expressions/expressions/loop-expressions/loops-and-infinite-loops.md). The scope of a loop label is from the point it is declared till the end of the loop expression. The scope does not extend into [items](../../items/items.md), [closures](../../statements-and-expressions/expressions/closure-expressions.md), [async blocks](../../statements-and-expressions/expressions/block-expressions/async-blocks.md#async-blocks), [const arguments](../../items/generic-parameters/const-generic-parameters-and-allowed-types.md), [const contexts](../../constant-evaluation/const-context.md), and the iterator expression of the defining [`for` loop](../../statements-and-expressions/expressions/loop-expressions/iterator-loops.md).

```rust
'a: for n in 0..3 {
    if n % 2 == 0 {
        break 'a;
    }
    fn inner() {
        // Using 'a here would be an error.
        // break 'a;
    }
}

// The label is in scope for the expression of `while` loops.
'a: while break 'a {}         // Loop does not run.
'a: while let _ = break 'a {} // Loop does not run.

// The label is not in scope in the defining `for` loop:
'a: for outer in 0..5 {
    // This will break the outer loop, skipping the inner loop and stopping
    // the outer loop.
    'a: for inner in { break 'a; 0..1 } {
        println!("{}", inner); // This does not run.
    }
    println!("{}", outer); // This does not run, either.
}

```

r[names.scopes.loop-label.shadow]
Loop labels may shadow labels of the same name in outer scopes. References to a label refer to the closest definition.

```rust
// Loop label shadowing example.
'a: for outer in 0..5 {
    'a: for inner in 0..5 {
        // This terminates the inner loop, but the outer loop continues to run.
        break 'a;
    }
}
```

Source: [`scopes`](https://doc.rust-lang.org/1.100.1/reference/names/scopes.html#loop-label-scopes).
