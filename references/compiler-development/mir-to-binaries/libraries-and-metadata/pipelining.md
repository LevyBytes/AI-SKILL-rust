# Pipelining: building on `rmeta` before codegen finishes

One trick to improve compile times is to start building a crate as soon as the
metadata for its dependencies is available.
For a library, there is no need to wait for the code generation of dependencies to finish.
Cargo implements this technique by telling `rustc` to emit an [`rmeta`](rlib-dylib-and-rmeta.md#rmeta) file for each
dependency as well as an [`rlib`](rlib-dylib-and-rmeta.md#rlib).
As early as it can, `rustc` will
save the `rmeta` file to disk before it continues to the code generation phase.
The compiler sends a JSON message to let the build tool know that it
can start building the next crate if possible.

The [crate loading](crate-loading.md) system is smart enough to know when it
sees an `rmeta` file to use that if the `rlib` is not there (or has only been partially written).

This pipelining isn't possible for binaries, because the linking phase will
require the code generation of all its dependencies.
In the future, it may be
possible to further improve this scenario by splitting linking into a separate
command (see [#64191](https://github.com/rust-lang/rust/issues/64191)).

Source: [`libs-and-metadata`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/backend/libs-and-metadata.md#pipelining).
