# Constant evaluation

- Open when an initializer is rejected as not constant, or when reading a `static` from a constant. [Constant evaluation: which expressions are constant expressions](constant-expressions.md).
- Open when a `const` uses arithmetic, `loop`, `if` or `match`, or borrows a temporary mutably in its final value. [Constant operators, borrows with extended scope, loops and matches](constant-operators-and-control-flow.md).
- Open when a mutable or interior mutable borrow inside a `const` fails with E0764, or when casting pointers there. [Constant borrows: transient, indirect and static places, with dereferences, casts and calls](transient-borrows-dereferences-casts-and-calls.md).
- Open when asking whether an array length, enum discriminant or const generic argument must be constant and may use generic parameters. [Const context: where evaluation at compile time is required](const-context.md).
- Open when declaring a `const fn` and its allowed body, or its behavior when called at run time, is in question. [Const functions](const-functions.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
