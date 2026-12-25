# Macro invocation: syntax and allowed positions

r[macro.invocation]

r[macro.invocation.syntax]

```grammar,macros
MacroInvocation ->
    SimplePath `!` DelimTokenTree

DelimTokenTree ->
      `(` TokenTree* `)`
    | `[` TokenTree* `]`
    | `{` TokenTree* `}`

TokenTree ->
    Token _except [delimiters][lex.token.delim]_ | DelimTokenTree

MacroInvocationSemi ->
      SimplePath `!` `(` TokenTree* `)` `;`
    | SimplePath `!` `[` TokenTree* `]` `;`
    | SimplePath `!` `{` TokenTree* `}`
```

r[macro.invocation.intro]
A macro invocation expands a macro at compile time and replaces the invocation with the result of the macro. Macros may be invoked in the following situations:

r[macro.invocation.expr]

* [Expressions](../statements-and-expressions/expressions/expressions.md) and [statements](../statements-and-expressions/statements/statements.md)

r[macro.invocation.pattern]

* [Patterns](../patterns/patterns.md)

r[macro.invocation.type]

* [Types](../type-system/types/types.md)

r[macro.invocation.item]

* [Items](../items/items.md) including [associated items](../items/associated-items/associated-items.md)

r[macro.invocation.nested]

* [`macro_rules`](macros-and-macro-rules-syntax.md) transcribers

r[macro.invocation.extern]

* [External blocks](../items/external-blocks/external-blocks.md)

r[macro.invocation.item-statement]
When used as an item or a statement, the MacroInvocationSemi form is used where a semicolon is required at the end when not using curly braces. [Visibility qualifiers](../names/visibility-and-privacy.md) are never allowed before a macro invocation or [`macro_rules`](macros-and-macro-rules-syntax.md) definition.

```rust
// Used as an expression.
let x = vec![1,2,3];

// Used as a statement.
println!("Hello!");

// Used in a pattern.
macro_rules! pat {
    ($i:ident) => (Some($i))
}

if let pat!(x) = Some(1) {
    assert_eq!(x, 1);
}

// Used in a type.
macro_rules! Tuple {
    { $A:ty, $B:ty } => { ($A, $B) };
}

type N2 = Tuple!(i32, i32);

// Used as an item.
# use std::cell::RefCell;
thread_local!(static FOO: RefCell<u32> = RefCell::new(1));

// Used as an associated item.
macro_rules! const_maker {
    ($t:ty, $v:tt) => { const CONST: $t = $v; };
}
trait T {
    const_maker!{i32, 7}
}

// Macro calls within macros.
macro_rules! example {
    () => { println!("Macro call in a macro!") };
}
// Outer macro `example` is expanded, then inner macro `println` is expanded.
example!();
```

Source: [`macros`](https://doc.rust-lang.org/1.100.1/reference/macros.html#macro-invocation).
