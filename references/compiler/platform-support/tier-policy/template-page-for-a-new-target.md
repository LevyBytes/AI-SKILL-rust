# `target-name-here`: the template for a target's documentation page

**Tier: 3**

One-sentence description of the target (e.g. CPU, OS)

## Target maintainers

[@Ghost](https://github.com/Ghost)
[@octocat](https://github.com/octocat)

## Requirements

Does the target support host tools, or only cross-compilation? Does the target
support std, or alloc (either with a default allocator, or if the user supplies
an allocator)?

Document the expectations of binaries built for the target. Do they assume
specific minimum features beyond the baseline of the CPU/environment/etc? What
version of the OS or environment do they expect?

Are there notable `#[target_feature(...)]` or `-C target-feature=` values that
programs may wish to use?

What calling convention does `extern "C"` use on the target? Where can the most
up-to-date calling convention and ABI documentation be found? Please link to
this information if publicly available.

What format do binaries use by default? ELF, PE, something else? Provide links
if the format is not standard.

## Building the target

If Rust doesn't build the target by default, how can users build it? Can users
just add it to the `target` list in `bootstrap.toml`?

## Building Rust programs

[No pre-compiled artifacts: build Rust with the target enabled, or `core` with `build-std`](../apple/x86-64h-apple-darwin.md#building-rust-programs).

## Testing

Does the target support running binaries, or do binaries have varying
expectations that prevent having a standard way to run them? If users can run
binaries, can they do so in some common emulator, or do they need native
hardware? Does the target support running the Rust testsuite?

## Cross-compilation toolchains and C code

Does the target support C code? If so, what toolchain target should users use
to build compatible C code? (This may match the target triple, or it may be a
toolchain for a different target triple, potentially with specific options or
caveats.)

Source: [`TEMPLATE`](https://doc.rust-lang.org/1.100.1/rustc/platform-support/TEMPLATE.html).
