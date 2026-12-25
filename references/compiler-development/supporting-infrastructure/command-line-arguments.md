# Command-line arguments: guidelines for new flags

Command-line flags are documented in the [rustc book](../../compiler/command-line-arguments/help-version-and-verbose.md). All *stable*
flags should be documented there. Unstable flags should be documented in the
[unstable book](../../unstable-features/the-unstable-book.md).

See the [forge guide for new options](https://forge.rust-lang.org/compiler/proposals-and-stabilization.html#compiler-flags) for details on the *procedure* for
adding a new command-line argument.

## Guidelines

- Flags should be orthogonal to each other. For example, if we'd have a
  json-emitting variant of multiple actions `foo` and `bar`, an additional
  `--json` flag is better than adding `--foo-json` and `--bar-json`.
- Avoid flags with the `no-` prefix. Instead, use the [`parse_bool`](https://github.com/rust-lang/rust/blob/e5335592e78354e33d798d20c04bcd677c1df62d/src/librustc_session/options.rs#L307-L313) function,
  such as `-C embed-bitcode=no`.
- Consider the behavior if the flag is passed multiple times. In some
  situations, the values should be accumulated (in order!). In other
  situations, subsequent flags should override previous flags (for example,
  the lint-level flags). And some flags (like `-o`) should generate an error
  if it is too ambiguous what multiple flags would mean.
- Always give options a long descriptive name, if only for more understandable
  compiler scripts.
- The `--verbose` flag is for adding verbose information to `rustc`
  output. For example, using it with the `--version`
  flag gives information about the hashes of the compiler code.
- Experimental flags and options must be guarded behind the `-Z unstable-options` flag.

Source: [`cli`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/cli.md).
