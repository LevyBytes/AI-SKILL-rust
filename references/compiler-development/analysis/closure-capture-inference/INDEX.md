# Closure capture inference

- Open when learning how closures become structs, or dumping MIR to see how a captured variable is borrowed. [Closure capture inference: a capture by shared reference](mir-of-a-closure-that-reads.md).
- Open when comparing the MIR of an `FnMut` closure with that of an `FnOnce` closure. [Closure capture examples: mutable borrow and move](mir-of-closures-that-mutate-or-move.md).
- Open when locating the code that lists a closure's captured variables, or logging `rustc_hir_typeck::upvar` with `RUSTC_LOG`. [How rustc finds upvars: `upvars_mentioned` and borrow types](how-rustc-finds-upvars.md).
- Open when stepping through `upvar.rs` in lldb, or following how consume, borrow and mutate events set `ByValue` or `ByRef`. [Upvar inference: `ExprUseVisitor`, `Delegate` callbacks and capture modes](expr-use-visitor-and-capture-modes.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
