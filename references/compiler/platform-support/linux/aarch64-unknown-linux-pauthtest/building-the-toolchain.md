# `aarch64-unknown-linux-pauthtest`: Building the toolchain

Building this target requires a pointer-authentication-enabled sysroot based on
a custom musl toolchain. The sysroot must be available on the system before
compilation. To build it, follow the instructions in the [build scripts
repo](https://github.com/access-softek/pauth-toolchain-build-scripts).

The target uses Clang, please make sure it is `v22.1.0` or higher. When using a
system-provided Clang, a compiler wrapper is required to supply the necessary
flags. Please consult the listing:

```sh
#!/usr/bin/env sh

clang \
  -target aarch64-unknown-linux-pauthtest \
  -march=armv8.3-a+pauth \
  --sysroot <toolchain_root>/aarch64-linux-pauthtest/usr \
  -resource-dir <toolchain_root>/lib/clang/<version> \
  --rtlib=compiler-rt \
  --ld-path=/usr/bin/ld.lld \
  --unwindlib=libunwind \
  -Wl,--dynamic-linker=<toolchain_root>/aarch64-linux-pauthtest/usr/lib/libc.so \
  -Wl,--rpath=<toolchain_root>/aarch64-linux-pauthtest/usr/lib \
  "$@"
```

Bootstrap validates the name of the configured C compiler, so when using a
wrapper its name must contain `clang`. A recommended name is
`aarch64-unknown-linux-pauthtest-clang`. Update the script to set `--sysroot`,
`-resource-dir`, `--dynamic-linker` and `--rpath` correctly by replacing
`<toolchain_root>` with the directory produced by the build scripts and the
`<version>` with LLVM's version. Make the wrapper executable.

To verify that the toolchain layout is correct, check that:

* the sysroot contains a pointer-authentication-enabled version of libunwind
  (`<toolchain_root>/aarch64-linux-pauthtest/usr/lib/libunwind.so`),
* the Clang resource directory contains the appropriate `compiler-rt` objects
  (`<toolchain_root>/lib/clang/<version>/lib/aarch64-unknown-linux-pauthtest/{clang_rt.crtbegin.o,clang_rt.crtend.o}`)

When using the AccessSoftek scripts to build the sysroot, the result includes a
Clang-based toolchain. In this case, no wrapper script is required,
`<toolchain_root>/bin/aarch64-linux-pauthtest-clang` can be used directly.

Source: [`aarch64-unknown-linux-pauthtest`](https://doc.rust-lang.org/1.100.1/rustc/platform-support/aarch64-unknown-linux-pauthtest.html#building-the-toolchain).
