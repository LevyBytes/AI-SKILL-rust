# How the compiler does it: goals, `ty::Ty`, parallelism and bootstrapping

## How it does it

Now that we have a high-level view of what the compiler does to your code,
let's take a high-level view of _how_ it does all that stuff.
There are a lot of constraints and conflicting goals that the compiler needs to
satisfy/optimize for.
For example,

- Compilation speed: how fast is it to compile a program?
  More/better compile-time analyses often means compilation is slower.
  - Also, we want to support incremental compilation, so we need to take that into account.
    How can we keep track of what work needs to be redone and
    what can be reused if the user modifies their program?
    - Also we can't store too much stuff in the incremental cache because
      it would take a long time to load from disk and it could take a lot
      of space on the user's system...
- Compiler memory usage: while compiling a program, we don't want to use more memory than we need.
- Program speed: how fast is your compiled program?
  More/better compile-time analyses often means the compiler can do better optimizations.
- Program size: how large is the compiled binary?
  Similar to the previous point.
- Compiler compilation speed: how long does it take to compile the compiler?
  This impacts contributors and compiler maintenance.
- Implementation complexity: building a compiler is one of the hardest
  things a person/group can do, and Rust is not a very simple language, so how
  do we make the compiler's code base manageable?
- Compiler correctness: the binaries produced by the compiler should do what
  the input programs says they do, and should continue to do so despite the
  tremendous amount of change constantly going on.
- Integration: a number of other tools need to use the compiler in
  various ways (e.g. `cargo`, `clippy`, `Miri`) that must be supported.
- Compiler stability: the compiler should not crash or fail ungracefully on the stable channel.
- Rust stability: the compiler must respect Rust's stability guarantees by not
  breaking programs that previously compiled despite the many changes that are
  always going on to its implementation.
- Limitations of other tools: `rustc` uses LLVM in its backend, and LLVM has some
  strengths we leverage and some aspects we need to work around.

So, as you continue your journey through the rest of the guide, keep these things in mind.
They will often inform decisions that we make.

## `ty::Ty`

Types are really important in Rust, and they form the core of a lot of compiler analyses.
The main type (in the compiler) that represents types (in the user's
program) is [`rustc_middle::ty::Ty`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_middle/ty/struct.Ty.html).
This is so important that we have a whole chapter
on [`ty::Ty`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_middle/ty/struct.Ty.html), but for now, we just want to mention that it exists and is the way
`rustc` represents types!

Also note that the [`rustc_middle::ty`](https://doc.rust-lang.org/beta/nightly-rustc/rustc_middle/ty/index.html) module defines the [`TyCtxt`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_middle/ty/struct.TyCtxt.html) struct we mentioned before.

## Parallelism

Compiler performance is a problem that we would like to improve on (and are always working on).
One aspect of that is parallelizing `rustc` itself.

Currently, there is only one part of rustc that is parallel by default:
[code generation](../parallel-compilation/state-of-parallel-rustc.md).

However, the rest of the compiler is still not yet parallel.
There have been lots of efforts spent on this, but it is generally a hard problem.
The current approach is to turn [`RefCell`](../../../core/cell/ref-cell-struct/ref-cell-struct.md)s into [`Mutex`](../../../std/sync/poison/mutex-struct/mutex-struct-and-examples.md)s -- that is, we
switch to thread-safe internal mutability.
However, there are ongoing
challenges with lock contention, maintaining query-system invariants under
concurrency, and the complexity of the code base.
One can try out the current work by enabling parallel compilation in `bootstrap.toml`.
It's still early days,
but there are already some promising performance improvements.

## Bootstrapping

`rustc` itself is written in Rust.
So how do we compile the compiler? We use an older compiler to compile the newer compiler.
This is called [_bootstrapping_](<https:/en.wikipedia.org/wiki/Bootstrapping_(compilers)>).

Bootstrapping has a lot of interesting implications.
For example, it means that one of the major users of Rust is the Rust compiler, so we are
constantly testing our own software ("eating our own dogfood").

For more details on bootstrapping, see [the bootstrapping section of the guide](../../bootstrapping/why-rust-compiles-itself.md).

Source: [`overview`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/overview.md#how-it-does-it).
