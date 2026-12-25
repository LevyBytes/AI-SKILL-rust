# Running a program on QEMU with `defmt` output through semihosting

Next, let's see how to run an embedded program on QEMU! This time we'll use the
`hello` example which actually does something. By default, this example uses `[defmt]`
and RTT to print text.

> **NOTE** `defmt` is a third-party dependency (i.e. non-core) widely used in the
> Embedded Rust ecosystem.

In order to read and decode the messages produced by `defmt` in the host, we need to
switch the RTT transport output to semihosting. When using real hardware this requires
a debug session but when using QEMU this Just Works.

Let's switch the dependencies:

```console
cargo remove defmt-rtt
cargo add defmt-semihosting
```

Open `src/lib.rs` and replace `use defmt_rtt as _;` by `use defmt_semihosting as _;`

Now we can build the example:

```console
cargo build --bin hello
```

The output binary will be located at
`target/thumbv7m-none-eabi/debug/hello`.

To run this binary on QEMU, the following command would be usually enough:

```console
qemu-system-arm \
  -cpu cortex-m3 \
  -machine lm3s6965evb \
  -nographic \
  -semihosting-config enable=on,target=native \
  -kernel target/thumbv7m-none-eabi/debug/hello
```

In our case, since we use `defmt`, the host will not be able to decode the output. Instead, we
will need a tool by Ferrous Systems named [`qemu-run`](https://github.com/knurling-rs/defmt/tree/main/qemu-run/):

```console
git clone git@github.com:knurling-rs/defmt.git
cd defmt/qemu-run/
cargo run -- --machine lm3s6965evb ../qemu-rs/target/thumbv7m-none-eabi/debug/hello
```

```text
Hello, world!
```

The command should successfully exit (exit code = 0) after printing the text. On
*nix you can check that with the following command:

```console
echo $?
```

```text
0
```

Source: [`qemu`](https://doc.rust-lang.org/1.100.1/embedded-book/start/qemu.html#running). CC BY-SA 4.0, split and reformatted.
