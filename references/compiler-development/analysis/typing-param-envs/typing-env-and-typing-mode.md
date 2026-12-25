# `TypingEnv` and `TypingMode`

## Typing/Parameter environments: Typing environments

When interacting with the type system there are a few variables to consider that can affect the results of trait solving.
The set of in-scope where clauses, and what phase of the compiler type system operations are being performed in (the [`ParamEnv`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_middle/ty/struct.ParamEnv.html) and [`TypingMode`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_middle/ty/type.TypingMode.html) structs respectively).

When an environment to perform type system operations in has not yet been created,
the [`TypingEnv`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_middle/ty/struct.TypingEnv.html) can be used to bundle all of the external context required into a single type.

Once a context to perform type system operations in has been created (e.g. an [`ObligationCtxt`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_trait_selection/traits/struct.ObligationCtxt.html) or [`FnCtxt`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_hir_typeck/fn_ctxt/struct.FnCtxt.html)) a `TypingEnv` is typically not stored anywhere as only the `TypingMode` is a property of the whole environment,
whereas different `ParamEnv`s can be used on a per-goal basis.

## Typing modes

Depending on what context we are performing type system operations in,
different behaviour may be required.
For example during coherence there are stronger requirements about when we can consider goals to not hold or when we can consider types to be unequal.

Tracking which "phase" of the compiler type system operations are being performed in is done by the [`TypingMode`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_middle/ty/type.TypingMode.html) enum.
The documentation on the `TypingMode` enum is quite good so instead of repeating it here verbatim we would recommend reading the API documentation directly.

Source: [`typing-parameter-envs`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/typing-parameter-envs.md).
