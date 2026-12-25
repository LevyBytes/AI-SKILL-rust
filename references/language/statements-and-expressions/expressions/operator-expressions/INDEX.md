# Operator expressions

- Open when asking which operators exist and how user types take part in them. [Operator expressions: built-in operators and overloading](operator-expressions.md).
- Open when integer arithmetic or a shift panics in debug builds, or when the compiler flags that control the check are needed. [Overflow](overflow.md).
- Open when borrowing an expression, or when `&&` means two borrows. [Borrow operators `&` and `&mut`](borrow-operators.md).
- Open when taking the address of a packed field or uninitialized place without making a reference. [Raw borrow operators `&raw const` and `&raw mut`](raw-borrow-operators.md).
- Open when following a pointer, and asking whether `Deref`, `DerefMut` or `unsafe` is involved. [The dereference operator `*`](the-dereference-operator.md).
- Open when `?` leaves a function early, and worked examples of what it produces or returns help. [The try propagation expression: `?` on `Result`, `Option` and `ControlFlow`](try-operator-on-option-result-and-control-flow.md).
- Open when the expansion with `branch` and `from_residual`, or the `From` conversion of an error, must be known. [The try propagation expression: desugaring of `?` and the types it accepts](try-operator-desugaring.md).
- Open when negating a number, or flipping bits or a boolean. [Negation operators `-` and `!`](negation-operators.md).
- Open when checking division, remainder, shift or bitwise behavior and the trait behind each symbol. [Arithmetic and logical binary operators](arithmetic-and-logical-binary-operators.md).
- Open when `==` or `<` borrows its operands, or comparisons cannot be chained. [Comparison operators](comparison-operators.md).
- Open when the right side of `&&` or `||` must run only if needed. [Lazy boolean operators](lazy-boolean-operators.md).
- Open when converting numbers, enums, characters or pointers with `as` and the exact result or its permission is in question. [Type casts with `as`](casts/INDEX.md).
- Open when `a = b` drops the old value, and the order of these steps matters. [Assignment expressions: basic assignments](basic-assignments.md).
- Open when assigning to several existing variables at once, as in `(a, b) = (b, a)`. [Destructuring assignments: syntax and desugaring](destructuring-assignment-syntax-and-desugaring.md).
- Open when a value borrowed as in `[x] = [&temp()]` is used later in the same statement, which fails with E0716. [Destructuring assignments: temporaries on the right side](temporaries-in-destructuring-assignment.md).
- Open when `+=` or a similar operator evaluates its right side first for primitive types. [Compound assignment expressions: syntax and operand types](compound-assignment-and-its-operand-types.md).
- Open when `x += x` compiles although the equal trait call does not, or overloaded operators run left to right. [Compound assignment expressions: evaluation order](evaluation-order-of-compound-assignment.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
