# QNX: building the target and Rust programs, and disabling RELRO

1. Create a `bootstrap.toml`

    Example content:

    ```toml
    profile = "compiler"
    change-id = 999999

    [build]
    host = ["x86_64-unknown-linux-gnu"]
    target = ["x86_64-unknown-linux-gnu", "aarch64-unknown-nto-qnx710"]
    ```

2. Compile the Rust toolchain with the QNX SDP environment loaded

    As noted above, we need the right environment variables for QNX SDP to work,
    and for `qcc` to be in your system PATH. Typically this is done by sourcing
    the `qnxsdp-env.sh` file (or equivalent for your host platform).

    To build on Linux, you would run:

    ```bash
    source ~/qnx710/qnxsdp-env.sh
    ./x.py build rustc library/core library/alloc library/std
    ```

## Building Rust programs

Rust does not ship pre-compiled artifacts for this target. To compile for this
target, you must either build Rust with the target enabled (see "Building the
target" above), or build your own copy of `core` by using `build-std` or
similar.

Compiled executables can run directly on QNX, either by including them in the
disk image, or copying them over the network to a running system.

Compiling C code requires the same environment variables to be set as compiling
the Rust toolchain (see above), to ensure `qcc` is used with proper arguments.
To ensure compatibility, do not specify any further arguments that for example
change calling conventions or memory layout.

## Disabling RELocation Read-Only (RELRO)

While not recommended by default, some QNX kernel setups may require the `RELRO`
to be disabled with `-C relro_level=off`, e.g. by adding it to the
`.cargo/config.toml` file:

```toml
[target.aarch64-unknown-nto-qnx700]
rustflags = ["-C", "relro_level=off"]
```

If your QNX kernel does not allow it, and `relro` is not disabled, running the
compiled binary would fail with `syntax error: ... unexpected` or similar. This
is due to kernel trying to interpret the compiled binary with `/bin/sh`, and
obviously failing. To verify that this is really the case, run your binary with
the `DL_DEBUG=all` env var, and look for this output. If you see it, you should
disable `relro` as described above.

```text
Resolution scope for Executable->/bin/sh:
        Executable->/bin/sh
        libc.so.4->/usr/lib/ldqnx-64.so.2
```

Source: [`nto-qnx`](https://doc.rust-lang.org/1.100.1/rustc/platform-support/nto-qnx.html#building-the-target).
