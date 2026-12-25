# The `rustc_*` crates in `compiler/` and how they depend on each other

The compiler is implemented in the various [`compiler/`](https://github.com/rust-lang/rust/tree/HEAD/compiler) crates.
The [`compiler/`](https://github.com/rust-lang/rust/tree/HEAD/compiler) crates all have names starting with `rustc_*`. These are a
collection of around 50 interdependent crates ranging in size from tiny to
huge. There is also the `rustc` crate which is the actual binary (i.e. the
`main` function); it doesn't actually do anything besides calling the
[`rustc_driver`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_driver/index.html) crate, which drives the various parts of compilation in other
crates.

The dependency order of these crates is complex, but roughly it is
something like this:

1. `rustc` (the binary) calls [`rustc_driver::main`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_driver/fn.main.html).
1. [`rustc_driver`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_driver/index.html) depends on a lot of other crates, but the main one is
   [`rustc_interface`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_interface/index.html).
1. [`rustc_interface`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_interface/index.html) depends on most of the other compiler crates. It is a
   fairly generic interface for driving the whole compilation.
1. Most of the other `rustc_*` crates depend on [`rustc_middle`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_middle/index.html), which defines
   a lot of central data structures in the compiler.
1. [`rustc_middle`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_middle/index.html) and most of the other crates depend on a handful of crates
   representing the early parts of the compiler (e.g. the parser), fundamental
   data structures (e.g. [`Span`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_span/struct.Span.html)), or error reporting:
   [`rustc_data_structures`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_data_structures/index.html), [`rustc_span`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_span/index.html), [`rustc_errors`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_errors/index.html), etc.

You can see the exact dependencies by running `cargo tree`,
just like you would for any other Rust package:

```console
cargo tree --package rustc_driver
```

One final thing: [`src/llvm-project`](https://github.com/rust-lang/rust/tree/HEAD/src/) is a submodule for our fork of LLVM.
During bootstrapping, LLVM is built and the [`compiler/rustc_llvm`](https://github.com/rust-lang/rust/tree/HEAD/compiler/rustc_llvm) crate
contains Rust wrappers around LLVM (which is written in C++), so that the
compiler can interface with it.

Most of this book is about the compiler, so we won't have any further
explanation of these crates here.

## Big picture

The dependency structure of the compiler is influenced by two main factors:

1. Organization. The compiler is a _huge_ codebase; it would be an impossibly
   large crate. In part, the dependency structure reflects the code structure
   of the compiler.
2. Compile-time. By breaking the compiler into multiple crates, we can take
   better advantage of incremental/parallel compilation using cargo. In
   particular, we try to have as few dependencies between crates as possible so
   that we don't have to rebuild as many crates if you change one.

At the very bottom of the dependency tree are a handful of crates that are used
by the whole compiler (e.g. [`rustc_span`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_span/index.html)). The very early parts of the
compilation process (e.g. [parsing and the Abstract Syntax Tree (`AST`)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_parse/index.html)) 
depend on only these.

After the [`AST`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_parse/index.html) is constructed and other early analysis is done, the
compiler's [query system](queries-demand-driven-compilation/invoking-and-executing-queries.md) gets set up. The query system is set up in a
clever way using function pointers. This allows us to break dependencies
between crates, allowing more parallel compilation. The query system is defined
in [`rustc_middle`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_middle/index.html), so nearly all subsequent parts of the compiler depend on
this crate. It is a really large crate, leading to long compile times. Some
efforts have been made to move stuff out of it with varying success. Another
side-effect is that sometimes related functionality gets scattered across
different crates. For example, linting functionality is found across earlier
parts of the crate, [`rustc_lint`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint/index.html), [`rustc_middle`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_middle/index.html), and other places.

Ideally there would be fewer, more cohesive crates, with incremental and
parallel compilation making sure compile times stay reasonable. However,
incremental and parallel compilation haven't gotten good enough for that yet,
so breaking things into separate crates has been our solution so far.

At the top of the dependency tree is [`rustc_driver`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_driver/index.html) and [`rustc_interface`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_interface/index.html)
which is an unstable wrapper around the query system helping drive various
stages of compilation. Other consumers of the compiler may use this interface
in different ways (e.g. [`rustdoc`](https://github.com/rust-lang/rust/tree/HEAD/src/tools/rustdoc) or maybe eventually `rust-analyzer`). The
[`rustc_driver`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_driver/index.html) crate first parses command line arguments and then uses
[`rustc_interface`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_interface/index.html) to drive the compilation to completion.

Source: [`compiler-src`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/compiler-src.md#compiler).
