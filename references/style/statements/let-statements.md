# Statements: `let` statements on one line and where to break them

Put a space after the `:` and on both sides of the `=` (if they are present).
Don't put a space before the semicolon.

```rust
// A comment.
let pattern: Type = expr;

let pattern;
let pattern: Type;
let pattern = expr;
```

If possible, format the declaration on a single line. If not possible, then try
splitting after the `=`, if the declaration fits on two lines. Block-indent the
expression.

```rust
let pattern: Type =
    expr;
```

If the first line still does not fit on a single line, split after the `:`, and
use block indentation. If the type requires multiple lines, even after
line-breaking after the `:`, then place the first line on the same line as the
`:`, subject to the [combining rules](../expressions/combinable-expressions.md#combinable-expressions).

```rust
let pattern:
    Type =
    expr;
```

e.g,

```rust
let Foo {
    f: abcd,
    g: qwer,
}: Foo<Bar> =
    Foo { f, g };

let (abcd,
    defg):
    Baz =
{ ... }
```

Source: [`statements`](https://doc.rust-lang.org/1.100.1/style-guide/statements.html).
