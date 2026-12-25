# Cross Compilation for Arm Linux

Unfortunately, 32-bit Arm machines are generally not the fastest around, and
they don't have much RAM. This means you are likely to be cross-compiling.

To do this, you need to give Rust a suitable linker to use - one that knows
the Arm architecture, and more importantly, knows where to find a suitable C
Library to link against.

To do that, you can add the `linker` property to your `.cargo/config.toml`.
Typically, you would refer to a suitable copy of GCC that was built as a
cross-compiler, alongside a C library.

```toml
[target.arm-unknown-linux-gnueabi]
linker = "arm-linux-gnueabi-gcc"
```

On Debian, you could install such a cross-compilation toolchain with
`apt install gcc-arm-linux-gnueabi`. For more exotic combinations, you might
need to build a bespoke version of GCC using [crosstool-ng](https://github.com/crosstool-ng/crosstool-ng).

Note that for GCC, all 32-bit Arm architectures are handled in the same build

- there are no separate Armv4T or Armv6 builds of GCC. The architecture is
selected with flags, like `-march=armv6`, but they aren't required for the
linker.

Let's assume we are on some Debian machine, and we want to build a basic Arm
Linux binary for a distribution using the GNU C Library, targeting Armv6 with
a hard-float ABI. Such a binary should work on a Raspberry Pi, for example.
The commands are:

```bash
sudo apt install -y gcc-arm-linux-gnueabihf
rustup target add arm-unknown-linux-gnueabihf
cargo new --bin armdemo
cd armdemo
mkdir .cargo
cat > .cargo/config.toml << EOF
[target.arm-unknown-linux-gnueabihf]
linker = "arm-linux-gnueabihf-gcc"
EOF
cargo build --target=arm-unknown-linux-gnueabihf
```

This will give us our ARM Linux binary for the GNU C Library with a soft-float ABI:

```console
$ file ./target/arm-unknown-linux-gnueabi/debug/armdemo
./target/arm-unknown-linux-gnueabi/debug/armdemo: ELF 32-bit LSB pie
  executable, ARM, EABI5 version 1 (SYSV), dynamically linked, interpreter
  /lib/ld-linux.so.3, BuildID[sha1]=dd0b9aa5ae876330fd4e2fcf393850f083ec7fcd,
  for GNU/Linux 3.2.0, with debug_info, not stripped
```

If you are building C code as part of your Rust project, you may want to
direct `cc-rs` to use an appropriate cross-compiler with the `CROSS_COMPILE`
environment variable. You may also want to set the CFLAGS environment variable
for the target. For example:

```bash
export CROSS_COMPILE=arm-linux-gnueabi
export CFLAGS_arm_unknown_linux_gnueabi="-march=armv6"
```

(Note that the dashes (`-`) turn to underscores (`_`) to form the name of the
CFLAGS environment variable)

If you are building for a Tier 3 target using `-Zbuild-std` (on Nightly Rust),
you need to set these variables as well:

```bash
export CXX_arm_unknown_linux_gnueabi=arm-linux-gnueabi-g++
export CC_arm_unknown_linux_gnueabi=arm-linux-gnueabi-gcc
cargo +nightly build -Zbuild-std --target=arm-unknown-linux-gnueabi
```

Source: [`arm-linux`](https://doc.rust-lang.org/1.100.1/rustc/platform-support/arm-linux.html#cross-compilation).
