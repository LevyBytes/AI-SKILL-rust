# `s390x-unknown-linux-gnu`: building the target, building Rust programs and testing

## Building the target

This target is distributed through `rustup`, and otherwise requires no
special configuration.

If you need to build your own Rust for some reason though, the target can be
enabled in `bootstrap.toml`. For example:

```toml
[build]
target = ["s390x-unknown-linux-gnu"]
```

## Building Rust programs

On a s390x Linux host, the `s390x-unknown-linux-gnu` target should be
automatically installed and used by default.

On a non-s390x host, add the target:

```bash
rustup target add s390x-unknown-linux-gnu
```

Then cross compile crates with:

```bash
cargo build --target s390x-unknown-linux-gnu
```

## Testing

[Testing and running the target, and cross builds on the host](../s390x-unknown-linux-musl.md#testing).

If you want to do native testing but do not have your own s390x
machine, there are several options how to get access to one:

* The [IBM LinuxONE Community Cloud](https://linuxone.cloud.marist.edu/) provides a
  self-service portal where you can create s390x virtual machine
  instances.  These are intended for temporary use (limited to 120 days).

* The [IBM LinuxONE Open Source Cloud](https://community.ibm.com/zsystems/form/l1cc-oss-vm-request/) provides
  permanent access to s390x machines.  This requires approval by IBM,
  which will normally be granted if you're planning to use the machine
  to work on an open-source project that is relevant to the IBM Z
  ecosystem - the Rust compiler would certainly qualify.

Source: [`s390x-unknown-linux-gnu`](https://doc.rust-lang.org/1.100.1/rustc/platform-support/s390x-unknown-linux-gnu.html#building-the-target).
