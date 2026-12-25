# Incremental compilation and the compiler backend

The compiler backend, the part involving LLVM, is using the query system but
it is not implemented in terms of queries itself.
As a consequence it does not automatically partake in dependency tracking.
However, the manual integration with the tracking system is pretty straight-forward.
The compiler simply tracks what queries get invoked when generating the initial LLVM version of each
codegen unit (CGU), which results in a dep-node for each CGU.
In subsequent compilation sessions it then tries to mark the dep-node for a CGU as green.
If it succeeds, it knows that the corresponding object and bitcode files on disk are still valid.
If it doesn't succeed, the entire CGU has to be recompiled.

This is the same approach that is used for regular queries.
The main differences are:

 - that we cannot easily compute a fingerprint for LLVM modules (because
   they are opaque C++ objects),

 - that the logic for dealing with cached values is rather different from
   regular queries because here we have bitcode and object files instead of
   serialized Rust values in the common result cache file, and

 - the operations around LLVM are so expensive in terms of computation time and
   memory consumption that we need to have tight control over what is
   executed when and what stays in memory for how long.

The query system could probably be extended with general purpose mechanisms to
deal with all of the above but so far that seemed like more trouble than it would save.

Source: [`incremental-compilation-in-detail`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/queries/incremental-compilation-in-detail.md#incremental-compilation-and-the-compiler-backend).
