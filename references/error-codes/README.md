# Error codes: cause, example and fix for each E code

Part of the [Rust 1.100 agent skill](../../README.md), this subskill gives Claude Code, Codex and other coding agents 514 reference pages. It covers every error code the compiler documents, grouped by subject, and the codes it no longer emits. Its catalog is [INDEX.md](INDEX.md); it installs with the parent skill, as described in [Install](../../README.md#install).

## What's inside

| Starting point | Used when |
| --- | --- |
| [Error codes: patterns and matching](patterns/INDEX.md) | An error code is reported because a `match`, `let` or parameter pattern is rejected. 28 pages. |
| [Error codes: constants, statics, `unsafe` and literals](constants-and-literals/INDEX.md) | An error code is reported because constant evaluation fails, `unsafe` is missing or a literal or comment is malformed. 16 pages. |
| [Error codes: types, casts, calls and fields](types-and-expressions/INDEX.md) | An error code is reported because types do not match, a cast is invalid, a method or field does not exist or a call has the wrong arguments. 56 pages. |
| [Error codes: traits, implementations and trait objects](traits/INDEX.md) | An error code is reported because a trait bound, `impl` block, associated item or trait object is rejected. 82 pages. |
| [Error codes: crates, linking, `main` and foreign functions](crates-and-abi/INDEX.md) | An error code is reported because a crate cannot be loaded, `main` is wrong or an ABI, linkage or intrinsic is rejected. 39 pages. |
| [Error codes: attributes, representation and unstable features](attributes/INDEX.md) | An error code is reported because an attribute, `repr`, `derive`, doc comment, lint level or feature gate is rejected. 41 pages. |
| [Error codes: generics, inference and `impl Trait`](generics/INDEX.md) | An error code is reported because a type cannot be inferred or a generic parameter, argument or `impl Trait` is misplaced. 26 pages. |
| [Error codes: lifetimes and outlives bounds](lifetimes/INDEX.md) | An error code is reported because a lifetime is missing, undeclared, too short or tied to the wrong borrow. 25 pages. |
| [Error codes: names, imports and visibility](names-and-modules/INDEX.md) | An error code is reported because a name, import or module cannot be found, is defined twice or is private. 34 pages. |
| [Error codes: ownership, borrowing and moves](borrowing-and-moves/INDEX.md) | An error code is reported because a value is used after a move, borrowed twice, dropped while borrowed or changed without `mut`. 31 pages. |
| [Error codes: loops, closures, coroutines and async](control-flow/INDEX.md) | An error code is reported because `break`, `return`, `yield`, `.await` or a closure is used where it is not allowed. 19 pages. |
| [Retired error codes](retired/INDEX.md) | An older compiler's output or an old article cites an error code that Rust 1.100 no longer emits. 117 pages. |

## When agents load this subskill

Open when a diagnostic carries a code such as E0382 or E0277 and needs its cause, example and fix.

## The work behind the references

The pages copy the official text and code of Rust 1.100.1, one subject to a file.

[Source provenance](../source-provenance.md) lists the upstream files and every kind of change.

## Contributing

Pull requests need an approved issue first, as [CONTRIBUTING](../../.github/CONTRIBUTING.md) explains.

## Sources and license

Skill reference documentation is interpreted content for use in open source projects. Check against [official documentation sources](https://doc.rust-lang.org/1.100.1/error_codes/error-index.html) when dealing with defects or issues that may come up from interpreting this skill's references.

Licensed under **Apache-2.0**; see [LICENSE](../../LICENSE). Part of the [Agent Kaizen](https://github.com/LevyBytes/agent-kaizen) skill library.
