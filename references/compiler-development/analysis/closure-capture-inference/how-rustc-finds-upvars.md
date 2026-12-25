# How rustc finds upvars: `upvars_mentioned` and borrow types

## Inferences in the compiler

Now let's dive into rustc code and see how all these inferences are done by the compiler.

Let's start with defining a term that we will be using quite a bit in the rest of the discussion -
*upvar*.
An **upvar** is a variable that is local to the function where the closure is defined.
So, in the above examples, **x** will be an upvar to the closure.
They are also sometimes referred to as the *free variables*,
meaning they are not bound to the context of the closure.
[`compiler/rustc_passes/src/upvars.rs`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_passes/upvars/index.html) defines a query called *upvars_mentioned*
for this purpose.

Other than lazy invocation,
one other thing that distinguishes a closure from a normal function is that it can use the upvars.
It borrows these upvars from its surrounding
context; therefore the compiler has to determine the upvar's borrow type.
The compiler starts with assigning an immutable borrow type and lowers the restriction
(that is, changes it from **immutable** to **mutable** to **move**) as needed, based on the usage.
In the Example 1 above,
the closure only uses the variable for printing but does not modify it in any way and therefore,
in the `mir_dump`, we find the borrow type for the upvar `x` to be immutable.
In example 2, however, the closure modifies `x` and increments it by some value.
Because of this mutation, the compiler, which
started off assigning `x` as an immutable reference type, has to adjust it as a mutable reference.
Likewise in the third example, the closure drops the vector and therefore this requires the variable
`x` to be moved into the closure.
Depending on the borrow kind, the closure has to implement the
appropriate trait: `Fn` trait for immutable borrow, `FnMut` for mutable borrow,
and `FnOnce` for move semantics.

Most of the code related to the closure is in the
[`compiler/rustc_hir_typeck/src/upvar.rs`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_hir_typeck/upvar/index.html) file and the data structures are
declared in the file [`compiler/rustc_middle/src/ty/mod.rs`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_middle/ty/index.html).

Before we go any further,
let's discuss how we can examine the flow of control through the rustc codebase.
For closures specifically,
set the `RUSTC_LOG` env variable as below and collect the output in a file:

```console
> RUSTC_LOG=rustc_hir_typeck::upvar rustc +stage1 -Z dump-mir=all \
    <.rs file to compile> 2> <file where the output will be dumped>
```

This uses the stage1 compiler and enables `debug!` logging for the `rustc_hir_typeck::upvar` module.

The other option is to step through the code using lldb or gdb.

Source: [`closure`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/closure.md#inferences-in-the-compiler).
