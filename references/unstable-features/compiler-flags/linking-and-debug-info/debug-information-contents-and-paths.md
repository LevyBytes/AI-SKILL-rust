# `-Z` flags for debug information: `remap-cwd-prefix`, `embed-source`, `src-hash-algorithm`, `split-dwarf-out-dir`, `debuginfo-for-profiling` and `debug-info-type-line-numbers`

## `remap-cwd-prefix`

The tracking issue for this feature is: [#87325](https://github.com/rust-lang/rust/issues/87325).

This flag will rewrite absolute paths under the current working directory,
replacing the current working directory prefix with a specified value.

The given value may be absolute or relative, or empty. This switch takes
precedence over `--remap-path-prefix` in case they would both match a given
path.

This flag helps to produce deterministic output, by removing the current working
directory from build output, while allowing the command line to be universally
reproducible, such that the same execution will work on all machines, regardless
of build environment.

Unlike passing the equivalent mapping through `--remap-path-prefix`, the current
working directory does not take part in incremental compilation's dependency
tracking. Building the same sources from different directories (for example, a
sandboxed or per-build checkout path) therefore reuses the incremental cache
rather than invalidating it.

### Example

```sh
# This would produce an absolute path to main.rs in build outputs of
# "./main.rs".
rustc -Z remap-cwd-prefix=. main.rs
```

## `embed-source`

This flag controls whether the compiler embeds the program source code text into
the object debug information section. It takes one of the following values:

* `y`, `yes`, `on` or `true`: put source code in debug info.
* `n`, `no`, `off`, `false` or no value: omit source code from debug info (the default).

This flag is ignored in configurations that don't emit DWARF debug information
and is ignored on non-LLVM backends. `-Z embed-source` requires DWARFv5. Use
`-Z dwarf-version=5` to control the compiler's DWARF target version and `-g` to
enable debug info generation.

## `src-hash-algorithm`

The tracking issue for this feature is: [#70401](https://github.com/rust-lang/rust/issues/70401).

The `-Z src-hash-algorithm` compiler flag controls which algorithm is used when hashing each source file. The hash is stored in the debug info and can be used by a debugger to verify the source code matches the executable.

Supported hash algorithms are: `md5`, `sha1`, and `sha256`. Note that not all hash algorithms are supported by all debug info formats.

By default, the compiler chooses the hash algorithm based on the target specification.

## `split-dwarf-out-dir`

On systems which use DWARF debug info this flag causes `.dwo` files produced
by `-C split-debuginfo` to be written to the specified directory rather than
placed next to the object files. This is mostly useful if you have a build
system which needs to control where to find compile outputs without running the
compiler and have to put your `.dwo` files in a separate directory.

## `debuginfo-for-profiling`

Emit extra debug info (currently it's [DWARF descriminators](https://llvm.org/doxygen/AddDiscriminators_8cpp.html)) to make a
sample profile more accurate. This flag is often used when creating a profile
for use with `-Cprofile-sample-use`.

## `debug-info-type-line-numbers`

This option causes additional type and line information to be emitted in debug
info to provide richer information to debuggers. This is currently off by
default as it causes some compilation scenarios to be noticeably slower.

Source: [`remap-cwd-prefix`](https://doc.rust-lang.org/1.100.1/unstable-book/compiler-flags/remap-cwd-prefix.html), [`embed-source`](https://doc.rust-lang.org/1.100.1/unstable-book/compiler-flags/embed-source.html), [`src-hash-algorithm`](https://doc.rust-lang.org/1.100.1/unstable-book/compiler-flags/src-hash-algorithm.html), [`split-dwarf-out-dir`](https://doc.rust-lang.org/1.100.1/unstable-book/compiler-flags/split-dwarf-out-dir.html), [`debuginfo_for_profiling`](https://doc.rust-lang.org/1.100.1/unstable-book/compiler-flags/debuginfo_for_profiling.html), [`debug_info_type_line_numbers`](https://doc.rust-lang.org/1.100.1/unstable-book/compiler-flags/debug_info_type_line_numbers.html).
