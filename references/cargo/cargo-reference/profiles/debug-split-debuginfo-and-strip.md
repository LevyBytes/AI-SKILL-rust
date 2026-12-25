# Debug information settings: `debug`, `split-debuginfo` and `strip`

## debug

The `debug` setting controls the [`-C debuginfo` flag](../../../compiler/command-line-arguments/codegen-options/debuginfo-split-debuginfo-and-strip.md#debuginfo) which controls the
amount of debug information included in the compiled binary.

The valid options are:

* `0`, `false`, or `"none"`: no debug info at all, default for [`release`](default-settings-of-built-in-profiles.md#release)
* `"line-directives-only"`: line info directives only. For the nvptx* targets this enables [profiling](https://reviews.llvm.org/D46061). For other use cases, `line-tables-only` is the better, more compatible choice.
* `"line-tables-only"`: line tables only. Generates the minimal amount of debug info for backtraces with filename/line number info, but not anything else, i.e. no variable or function parameter info.
* `1` or `"limited"`: debug info without type or variable-level information. Generates more detailed module-level info than `line-tables-only`.
* `2`, `true`, or `"full"`: full debug info, default for [`dev`](default-settings-of-built-in-profiles.md#dev)

For more information on what each option does see `rustc`'s docs on [debuginfo](../../../compiler/command-line-arguments/codegen-options/debuginfo-split-debuginfo-and-strip.md#debuginfo).

You may wish to also configure the [`split-debuginfo`](#split-debuginfo) option
depending on your needs as well.

> **MSRV:** 1.71 is required for `none`, `limited`, `full`, `line-directives-only`, and `line-tables-only`

## split-debuginfo

The `split-debuginfo` setting controls the [`-C split-debuginfo` flag](../../../compiler/command-line-arguments/codegen-options/debuginfo-split-debuginfo-and-strip.md#split-debuginfo) which
controls whether debug information, if generated, is either placed in the
executable itself or adjacent to it.

This option is a string and acceptable values are the same as those the
[compiler accepts](../../../compiler/command-line-arguments/codegen-options/debuginfo-split-debuginfo-and-strip.md#split-debuginfo). The default value for this option
is `unpacked` on macOS for profiles that have debug information otherwise
enabled. Otherwise the default for this option is [documented with rustc](../../../compiler/command-line-arguments/codegen-options/debuginfo-split-debuginfo-and-strip.md#split-debuginfo) and is platform-specific. Some options are only
available on the [nightly channel](../../../book/appendix/stability-without-stagnation.md). The Cargo default may change in the future
once more testing has been performed, and support for DWARF is stabilized.

Be aware that Cargo and rustc have different defaults for this option. This
option exists to allow Cargo to experiment on different combinations of flags
thus providing better debugging and developer experience.

## strip

The `strip` option controls the [`-C strip` flag](../../../compiler/command-line-arguments/codegen-options/debuginfo-split-debuginfo-and-strip.md#strip), which directs rustc to
strip either symbols or debuginfo from a binary. This can be enabled like so:

```toml
[package]
# ...

[profile.release]
strip = "debuginfo"
```

Possible string values of `strip` are `"none"`, `"debuginfo"`, and `"symbols"`.
The default is `"none"`.

You can also configure this option with the boolean values `true` or `false`.
`strip = true` is equivalent to `strip = "symbols"`. `strip = false` is
equivalent to `strip = "none"` and disables `strip` completely.

Source: [`profiles`](https://doc.rust-lang.org/1.100.1/cargo/reference/profiles.html#debug).
