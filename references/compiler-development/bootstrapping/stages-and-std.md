# Stages and `std`: which library each compiler links and uses, also when cross-compiling

## Stages and `std`

Note that there are two `std` libraries in play here:

1. The library _linked_ to `stageN/rustc`, which was built by stage N-1 (stage N-1 `std`)
2. The library _used to compile programs_ with `stageN/rustc`,
   which was built by stage N (stage N `std`).

Stage N `std` is pretty much necessary for any useful work with the stage N compiler.
Without it, you can only compile programs with `#![no_core]` -- not terribly useful!

The reason these need to be different is because they aren't necessarily
ABI-compatible: there could be new layout optimizations, changes to `MIR`,
or other changes to Rust metadata on `nightly` that aren't present in beta.

This is also where `--keep-stage 1 library/std` comes into play.
Since most changes to the compiler don't actually change the ABI, once you've produced a
`std` in `stage1`, you can probably just reuse it with a different compiler.
If the ABI hasn't changed, you're good to go; no need to spend time recompiling that `std`.
The flag `--keep-stage` simply instructs the build script to assume
the previous compile is fine and copies those artifacts into the appropriate place,
skipping the `cargo` invocation.

## Cross-compiling rustc

*Cross-compiling* is the process of compiling code that will run on another architecture.
For instance, you might want to build an ARM version of rustc using an x86 machine.
Building `stage2` `std` is different when you are cross-compiling.

This is because `./x` uses the following logic: if `HOST` and `TARGET` are the same,
it will reuse `stage1` `std` for `stage2`!
This is sound because `stage1`
`std` was compiled with the `stage1` compiler, i.e. a compiler using the source
code you currently have checked out.
So it should be identical (and therefore
ABI-compatible) to the `std` that `stage2/rustc` would compile.

However, when cross-compiling, `stage1` `std` will only run on the host.
So, the `stage2` compiler has to recompile `std` for the target.

(See in the table how `stage2` only builds non-host `std` targets).

Source: [`what-bootstrapping-does`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/building/bootstrapping/what-bootstrapping-does.md#stages-and-std).
