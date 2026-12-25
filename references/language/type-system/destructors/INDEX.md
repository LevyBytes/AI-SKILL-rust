# Destructors

- Open when a value goes out of scope, and the order for its fields, elements or captured variables matters. [Destructors: what is dropped and in which order](destructors.md).
- Open when determining which statement, block or `match` arm ends the life of a value. [Drop scopes and how they nest](drop-scopes.md).
- Open when arguments are dropped after local variables, or are bound by patterns. [Scopes of function parameters](scopes-of-function-parameters.md).
- Open when locals are dropped at the end of their block or arm, and guards or alternatives are involved. [Scopes of local variables: `let` bindings and `match` arms](drop-scopes-of-let-bindings-and-match-arms.md).
- Open when one pattern binds several values and their order of cleanup matters. [Scopes of local variables: drop order within a pattern](drop-order-of-variables-in-patterns.md).
- Open when an unnamed value lives until the end of a statement, condition or function, or when operands are dropped because an expression is left early. [Temporary scopes and operands](temporary-scopes-and-operands.md).
- Open when `let x = &temp();` works, or a borrowed literal is `'static`. [Constant promotion and temporary lifetime extension](temporary-lifetime-extension-and-promotion.md).
- Open when a `ref` or destructuring `let` keeps the temporary on its right side alive. [Extending based on patterns](extending-based-on-patterns.md).
- Open when a borrow inside a tuple, struct, block or `if` of a `let` keeps its temporary alive. [Extending based on expressions, with expressions with extended temporary scopes](extending-expressions-with-examples.md).
- Open when E0716 reports a temporary dropped while borrowed, and similar failing cases help. [Expressions without extended temporary scopes](expressions-without-extended-temporary-scopes.md).
- Open when cleanup is skipped on purpose, or lost through `exit`, `abort` or a non-unwinding ABI. [Not running destructors: `mem::forget`, `ManuallyDrop` and process exit](not-running-destructors.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
