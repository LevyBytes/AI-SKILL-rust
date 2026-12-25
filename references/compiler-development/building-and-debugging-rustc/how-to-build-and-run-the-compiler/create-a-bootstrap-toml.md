# Create a `bootstrap.toml` with `./x setup`

To start, run `./x setup` and select the `compiler` defaults.
This will do some initialization and create a `bootstrap.toml` for you with reasonable defaults.
If you use a different default (which
you'll likely want to do if you want to contribute to an area of rust other than the compiler, such
as rustdoc), make sure to read information about that default (located in `src/bootstrap/defaults`)
as the build process may be different for other defaults.

Alternatively, you can write `bootstrap.toml` by hand.
See `bootstrap.example.toml` for all the available settings and what they do.
See `src/bootstrap/defaults` for common settings to change.

If you have already built `rustc` and you change settings related to LLVM, then you may have to
execute `./x clean --all` for subsequent configuration changes to take effect.
Note that `./x clean` will not cause a rebuild of LLVM.

Source: [`how-to-build-and-run`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/building/how-to-build-and-run.md#create-a-bootstraptoml).
