# Scopes that resolve a macro invocation; scoping, exporting, and importing

## Macro invocation

r[macro.invocation.name-resolution]

Macros invocations can be resolved via two kinds of scopes:

- Textual Scope
  - [Textual scope `macro_rules`](textual-scope-of-macro-rules-macros.md)
- Path-based scope
  - [Path-based scope `macro_rules`](path-based-scope.md)
  - [Procedural macros](procedural-macros.md)

## Scoping, exporting, and importing

r[macro.decl.scope]

r[macro.decl.scope.intro]
For historical reasons, the scoping of macros by example does not work entirely like items. Macros have two forms of scope: textual scope, and path-based scope. Textual scope is based on the order that things appear in source files, or even across multiple files, and is the default scoping. It is explained further below. Path-based scope works exactly the same way that item scoping does. The scoping, exporting, and importing of macros is controlled largely by attributes.

r[macro.decl.scope.unqualified]
When a macro is invoked by an unqualified identifier (not part of a multi-part path), it is first looked up in textual scoping. If this does not yield any results, then it is looked up in path-based scoping. If the macro's name is qualified with a path, then it is only looked up in path-based scoping.

```rust,ignore
use lazy_static::lazy_static; // Path-based import.

macro_rules! lazy_static { // Textual definition.
    (lazy) => {};
}

lazy_static!{lazy} // Textual lookup finds our macro first.
self::lazy_static!{} // Path-based lookup ignores our macro, finds imported one.
```

Source: [`macros`](https://doc.rust-lang.org/1.100.1/reference/macros.html), [`macros-by-example`](https://doc.rust-lang.org/1.100.1/reference/macros-by-example.html).
