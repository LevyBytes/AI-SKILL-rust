# What the compiler does to your code: `AST` lowering, `MIR` lowering and code generation

## `AST` lowering

Next the `AST` is converted into [High-Level Intermediate Representation
(`HIR`)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_hir/index.html), a more compiler-friendly representation of the `AST`.
This process is called "lowering" and involves a lot of desugaring (the expansion and
formalizing of shortened or abbreviated syntax constructs) of things like loops and `async fn`.

We then use the `HIR` to do [*type inference*](../../analysis/type-inference/inference-context.md) (the process of automatic
detection of the type of an expression), [*trait solving*](../../analysis/trait-solving/trait-resolution-overview.md) (the process of
pairing up an impl with each reference to a `trait`), and [*type checking*](../../analysis/hir-type-checking/type-collection-and-body-checking.md).
Type checking is the process of converting the types found in the `HIR` ([`hir::Ty`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_hir/hir/struct.Ty.html)),
which represent what the user wrote, into the internal representation used by
the compiler ([`Ty<'tcx>`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_middle/ty/struct.Ty.html)).
It's called type checking because the information
is used to verify the type safety, correctness and coherence of the types used in the program.

## `MIR` lowering

The `HIR` is further lowered to `MIR`
(used for [borrow checking](../../analysis/the-borrow-checker/mir-borrow-check.md)) by constructing the `THIR`  (an even more desugared `HIR` used for
pattern and exhaustiveness checking) to convert into `MIR`.

We do [many optimizations on the MIR](../../mir-to-binaries/mir-optimizations.md) because it is generic and that
improves later code generation and compilation speed.
It is easier to do some optimizations at `MIR` level than at `LLVM-IR` level.
For example LLVM doesn't seem
to be able to optimize the pattern the [`simplify_try`](https://github.com/rust-lang/rust/pull/66282) `MIR`-opt looks for.

Rust code is also [_monomorphized_](https://en.wikipedia.org/wiki/Monomorphization) during code generation, which means making
copies of all the generic code with the type parameters replaced by concrete types.
To do this, we need to collect a list of what concrete types to generate code for.
This is called _monomorphization collection_ and it happens at the `MIR` level.

## Code generation

We then begin what is simply called _code generation_ or _codegen_.
The [code generation stage](../../mir-to-binaries/code-generation/what-is-llvm-and-how-rustc-uses-it.md) is when higher-level representations of source are
turned into an executable binary.
Since `rustc` uses LLVM for code generation,
the first step is to convert the `MIR` to `LLVM-IR`.
This is where the `MIR` is actually monomorphized.
The `LLVM-IR` is passed to LLVM, which does a lot more
optimizations on it, emitting machine code which is basically assembly code
with additional low-level types and annotations added (e.g. an ELF object or
`WASM`).
The different libraries/binaries are then linked together to produce the final binary.

Source: [`overview`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/overview.md#ast-lowering).
