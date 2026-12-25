# Async closures ("coroutine-closures")

- Open when reading or changing `ClosureKind::CoroutineClosure`, `TyKind::CoroutineClosure` or `CoroutineClosureArgsParts`. [Coroutine-closures: representation in HIR and `rustc_middle::ty`](representation-in-hir-and-ty.md).
- Open when an async closure is rejected where a regular callable is expected, or lending from the closure matters. [Trait hierarchy: `AsyncFn*`, and when async closures implement `Fn*`](async-fn-traits-and-regular-fn-traits.md).
- Open when `AsyncFnOnce::call_once` needs its synthesized MIR body, or a call resolves to `ConstructCoroutineInClosureShim`. [Async closures: the by-move body, borrow checking and instance resolution](by-move-body-and-instance-resolution.md).
- Open when argument or output types of an async closure are deduced from `AsyncFn*` or `Fn*` bounds. [Async closures: closure signature inference](closure-signature-inference.md).
- Open when deciding which captures the child coroutine moves and which it borrows from its parent closure. [Async closures: upvar analysis](upvar-analysis.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
