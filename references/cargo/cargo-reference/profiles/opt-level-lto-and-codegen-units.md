# Profile settings for optimization: `opt-level`, `lto` and `codegen-units`

## Profile settings

The following is a list of settings that can be controlled in a profile.

## opt-level

The `opt-level` setting controls the [`-C opt-level` flag](../../../compiler/command-line-arguments/codegen-options/opt-level-codegen-units-vectorizing-and-incremental.md#opt-level) which controls the level
of optimization. Higher optimization levels may produce faster runtime code at
the expense of longer compiler times. Higher levels may also change and
rearrange the compiled code which may make it harder to use with a debugger.

The valid options are:

* `0`: no optimizations
* `1`: basic optimizations
* `2`: some optimizations
* `3`: all optimizations
* `"s"`: optimize for binary size
* `"z"`: optimize for binary size, but also turn off loop vectorization.

It is recommended to experiment with different levels to find the right
balance for your project. There may be surprising results, such as level `3`
being slower than `2`, or the `"s"` and `"z"` levels not being necessarily
smaller. You may also want to reevaluate your settings over time as newer
versions of `rustc` change optimization behavior.

See also [Profile Guided Optimization](../../../compiler/profile-guided-optimization/what-it-does-and-which-method-to-choose.md) for more advanced optimization
techniques.

## lto

The `lto` setting controls `rustc`'s [`-C lto`](../../../compiler/command-line-arguments/codegen-options/lto-linker-plugin-lto-and-embed-bitcode.md#lto), [`-C linker-plugin-lto`](../../../compiler/command-line-arguments/codegen-options/lto-linker-plugin-lto-and-embed-bitcode.md#linker-plugin-lto), and
[`-C embed-bitcode`](../../../compiler/command-line-arguments/codegen-options/lto-linker-plugin-lto-and-embed-bitcode.md#embed-bitcode) options, which control LLVM's [link time optimizations](https://llvm.org/docs/LinkTimeOptimization.html).
LTO can produce better optimized code, using whole-program analysis, at the cost
of longer linking time.

The valid options are:

* `true` or `"fat"`: Performs "fat" LTO which attempts to perform
  optimizations across all crates within the dependency graph.
* `"thin"`: Performs ["thin" LTO](http://blog.llvm.org/2016/06/thinlto-scalable-and-incremental-lto.html). This is similar to "fat", but takes
  substantially less time to run while still achieving performance gains
  similar to "fat".
* `false`: Performs "thin local LTO" which performs "thin" LTO on the local
  crate only across its [codegen units](#codegen-units). No LTO is performed
  if codegen units is 1 or [opt-level](#opt-level) is 0.
* `"off"`: Disables LTO.

See the [linker-plugin-lto chapter](../../../compiler/linker-plugin-based-lto/enabling-it-and-choosing-the-plugin.md) if you are interested in cross-language LTO.
This is not yet supported natively in Cargo, but can be performed via
`RUSTFLAGS`.

## codegen-units

The `codegen-units` setting controls the [`-C codegen-units` flag](../../../compiler/command-line-arguments/codegen-options/opt-level-codegen-units-vectorizing-and-incremental.md#codegen-units) which
controls how many "code generation units" a crate will be split into. More
code generation units allows more of a crate to be processed in parallel
possibly reducing compile time, but may produce slower code.

This option takes an integer greater than 0.

The default is 256 for [incremental](incremental.md) builds, and 16 for
non-incremental builds.

Source: [`profiles`](https://doc.rust-lang.org/1.100.1/cargo/reference/profiles.html#profile-settings).
