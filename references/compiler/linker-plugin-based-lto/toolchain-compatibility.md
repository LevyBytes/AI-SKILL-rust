# Toolchain Compatibility: matching Clang and `rustc` LLVM versions

In order for this kind of LTO to work, the LLVM linker plugin must be able to
handle the LLVM bitcode produced by `rustc` and by compilers of all
interoperable languages. A good rule of thumb is to use an LLVM linker plugin
whose version is at least as new as the newest compiler involved.

Best results are achieved by using a `rustc` and LLVM compilers that are based
on the exact same version of LLVM. One can use `rustc -vV` in order to view
the LLVM used by a given `rustc` version. Note that the version number given
here is only an approximation as Rust sometimes uses unstable revisions of
LLVM. However, the approximation is usually reliable.

The following table shows known good combinations of toolchain versions.

| Rust Version | Clang Version |
|--------------|---------------|
| 1.34 - 1.37  |       8       |
| 1.38 - 1.44  |       9       |
| 1.45 - 1.46  |      10       |
| 1.47 - 1.51  |      11       |
| 1.52 - 1.55  |      12       |
| 1.56 - 1.59  |      13       |
| 1.60 - 1.64  |      14       |
| 1.65 - 1.69  |      15       |
| 1.70 - 1.72  |      16       |
| 1.73 - 1.77  |      17       |
| 1.78 - 1.81  |      18       |
| 1.82 - 1.86  |      19       |
| 1.87 - 1.90  |      20       |
| 1.91 - 1.94  |      21       |

Note that the compatibility policy for this feature might change in the future.

Source: [`linker-plugin-lto`](https://doc.rust-lang.org/1.100.1/rustc/linker-plugin-lto.html#toolchain-compatibility).
