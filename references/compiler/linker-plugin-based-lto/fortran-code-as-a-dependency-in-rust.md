# Fortran code as a dependency in Rust

Rust code can also be linked together with Fortran code compiled by LLVM `flang`.
The following examples demonstrate fat LTO usage, as LLVM `flang` has WIP status for
thin LTO. The same approach can be applied to compile C and C++ code with fat LTO.

Using `rustc` directly:

```bash
# Compile Fortran code with `-flto=full`
flang ./ftnlib.f90 -flto=full -c -o ./ftnlib.f90.o -O3
# Create a static library from the Fortran code
ar crus ./libftn.a ./ftnlib.f90.o

# Invoke `rustc` with the additional arguments, `-Clto=fat` is mandatory
rustc -Clinker-plugin-lto -Clto=fat -Clink-arg=path/to/libftn.a -Copt-level=3 -Clinker=flang -C default-linker-libraries=yes -Clink-arg=-fuse-ld=lld ./main.rs
```

Using `cargo` directly:

```bash
# Compile Fortran code with `-flto=full`
flang ./ftnlib.f90 -flto=full -c -o ./ftnlib.f90.o -O3
# Create a static library from the Fortran code
ar crus ./libftn.a ./ftnlib.f90.o

# Set the linking arguments via RUSTFLAGS, `-Clto=fat` is mandatory
RUSTFLAGS="-Clinker-plugin-lto -Clto=fat -Clink-arg=path/to/libftn.a -Clinker=flang -C default-linker-libraries=yes -Clink-arg=-fuse-ld=lld" cargo build --release
```

Note, LLVM `flang` can be used as a linker driver starting from flang 21.1.8.
The `-C default-linker-libraries=yes` option may be omitted if the Fortran
runtime is not required; however, most Fortran code depends on the runtime,
so enabling default linker libraries is usually necessary.

Source: [`linker-plugin-lto`](https://doc.rust-lang.org/1.100.1/rustc/linker-plugin-lto.html#fortran-code-as-a-dependency-in-rust).
