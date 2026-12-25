# Compiler error codes

[Area overview](README.md).

- Open when an error code is reported because a `match`, `let` or parameter pattern is rejected. [Error codes: patterns and matching](patterns/INDEX.md).
- Open when an error code is reported because constant evaluation fails, `unsafe` is missing or a literal or comment is malformed. [Error codes: constants, statics, `unsafe` and literals](constants-and-literals/INDEX.md).
- Open when an error code is reported because types do not match, a cast is invalid, a method or field does not exist or a call has the wrong arguments. [Error codes: types, casts, calls and fields](types-and-expressions/INDEX.md).
- Open when an error code is reported because a trait bound, `impl` block, associated item or trait object is rejected. [Error codes: traits, implementations and trait objects](traits/INDEX.md).
- Open when an error code is reported because a crate cannot be loaded, `main` is wrong or an ABI, linkage or intrinsic is rejected. [Error codes: crates, linking, `main` and foreign functions](crates-and-abi/INDEX.md).
- Open when an error code is reported because an attribute, `repr`, `derive`, doc comment, lint level or feature gate is rejected. [Error codes: attributes, representation and unstable features](attributes/INDEX.md).
- Open when an error code is reported because a type cannot be inferred or a generic parameter, argument or `impl Trait` is misplaced. [Error codes: generics, inference and `impl Trait`](generics/INDEX.md).
- Open when an error code is reported because a lifetime is missing, undeclared, too short or tied to the wrong borrow. [Error codes: lifetimes and outlives bounds](lifetimes/INDEX.md).
- Open when an error code is reported because a name, import or module cannot be found, is defined twice or is private. [Error codes: names, imports and visibility](names-and-modules/INDEX.md).
- Open when an error code is reported because a value is used after a move, borrowed twice, dropped while borrowed or changed without `mut`. [Error codes: ownership, borrowing and moves](borrowing-and-moves/INDEX.md).
- Open when an error code is reported because `break`, `return`, `yield`, `.await` or a closure is used where it is not allowed. [Error codes: loops, closures, coroutines and async](control-flow/INDEX.md).
- Open when an older compiler's output or an old article cites an error code that Rust 1.100 no longer emits. [Retired error codes](retired/INDEX.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
