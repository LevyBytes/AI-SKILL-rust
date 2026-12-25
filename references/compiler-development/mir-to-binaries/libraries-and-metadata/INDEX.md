# Libraries and metadata

- Open when asking what a compiled dependency contains and which file format rustc reads. [Crate libraries: `rlib`, `dylib` and `rmeta` files](rlib-dylib-and-rmeta.md).
- Open when the compiler refuses a dependency from another version, or metadata contents must be encoded. [Crate metadata: `CrateRoot`, SVH and `StableCrateId`](metadata.md).
- Open when a dependency must be found through `--extern`, `-L` directories or the sysroot. [Crate loading: `CStore` and `CrateLocator`](crate-loading.md).
- Open when Cargo starts a dependent crate while its dependency still generates code, using JSON artifact messages. [Pipelining: building on `rmeta` before codegen finishes](pipelining.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
