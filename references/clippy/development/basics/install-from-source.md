# Installing Clippy from source as a toolchain

## Install from source

If you are hacking on Clippy and want to install it from source, do the
following:

From the Clippy project root, run the following command to build the Clippy
binaries and copy them into the toolchain directory. This will create a new
toolchain called `clippy` by default, see `cargo dev setup toolchain --help`
for other options.

```terminal
cargo dev setup toolchain
```

Now you may run `cargo +clippy clippy` in any project using the new toolchain.

```terminal
cd my-project
cargo +clippy clippy
```

...or `clippy-driver`

```terminal
clippy-driver +clippy <filename>
```

If you no longer need the toolchain it can be uninstalled using `rustup`:

```terminal
rustup toolchain uninstall clippy
```

> **DO NOT** install using `cargo install --path . --force` since this will
> overwrite rustup
> [proxies](https://rust-lang.github.io/rustup/concepts/proxies.html). That is,
> `~/.cargo/bin/cargo-clippy` and `~/.cargo/bin/clippy-driver` should be hard or
> soft links to `~/.cargo/bin/rustup`. You can repair these by running `rustup update`.

Source: [`basics`](https://doc.rust-lang.org/1.100.1/clippy/development/basics.html#install-from-source).
