# `sparc-unknown-none-elf`: cross-compilation toolchains and C code, BCC2 toolchain configuration

This target was initially tested using [BCC2](https://www.gaisler.com/index.php/downloads/compilers) from Gaisler, along with the TSIM
Leon3 processor simulator. Both [BCC2](https://www.gaisler.com/index.php/downloads/compilers) GCC and [BCC2](https://www.gaisler.com/index.php/downloads/compilers) Clang have been shown to
work. To work with these tools, your project configuration should contain
something like:

`.cargo/config.toml`:

```toml
[target.sparc-unknown-none-elf]
linker = "sparc-gaisler-elf-gcc"
runner = "tsim-leon3"

[build]
target = ["sparc-unknown-none-elf"]
rustflags = "-Ctarget-cpu=leon3"
```

With this configuration, running `cargo run` will compile your code for the
SPARC V8 compatible Gaisler Leon3 processor and then start the `tsim-leon3`
simulator. The `libcore` was pre-compiled as part of the `rustc` compilation
process using the SPARC V7 baseline, but if you are using a nightly toolchain
you can use the
[`-Z build-std=core`](../../../../cargo/cargo-reference/unstable-features/compiler-and-profile-settings/build-std.md#build-std)
option to rebuild `libcore` from source. This may be useful if you want to
compile it for SPARC V8 and take advantage of the extra instructions.

`.cargo/config.toml`:

```toml
[target.sparc-unknown-none-elf]
linker = "sparc-gaisler-elf-gcc"
runner = "tsim-leon3"

[build]
target = ["sparc-unknown-none-elf"]
rustflags = "-Ctarget-cpu=leon3"

[unstable]
build-std = ["core"]
```

Either way, once the simulator is running, simply enter the command `run` to
start the code executing in the simulator.

The default C toolchain libraries are linked in, so with the Gaisler [BCC2](https://www.gaisler.com/index.php/downloads/compilers)
toolchain, and using its default Leon3 BSP, you can use call the C `putchar`
function and friends to output to the simulator console. The default linker
script is also appropriate for the Leon3 simulator, so no linker script is
required.

Source: [`sparc-unknown-none-elf`](https://doc.rust-lang.org/1.100.1/rustc/platform-support/sparc-unknown-none-elf.html#cross-compilation-toolchains-and-c-code).
