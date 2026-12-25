# The `windows_subsystem` attribute

r[runtime.windows_subsystem]

r[runtime.windows_subsystem.intro]
The *`windows_subsystem` [attribute](items/generic-parameters/generic-parameters.md)* sets the [subsystem](https://msdn.microsoft.com/en-us/library/fcc1zstk.aspx) when linking on a Windows target.

> [!EXAMPLE]
> ```rust
> #![windows_subsystem = "windows"]
> ```

r[runtime.windows_subsystem.syntax]
The `windows_subsystem` attribute uses the [MetaNameValueStr](attributes/meta-item-attribute-syntax.md) syntax. Accepted values are `"console"` and `"windows"`.

r[runtime.windows_subsystem.allowed-positions]
The `windows_subsystem` attribute may only be applied to the crate root.

r[runtime.windows_subsystem.duplicates]
Only the first use of `windows_subsystem` has effect.

> [!NOTE]
> `rustc` lints against any use following the first. This may become an error in the future.

r[runtime.windows_subsystem.ignored]
The `windows_subsystem` attribute is ignored on non-Windows targets and non-`bin` [crate types](crate-types-and-linkage.md).

r[runtime.windows_subsystem.console]
The `"console"` subsystem is the default. If a console process is run from an existing console then it will be attached to that console; otherwise a new console window will be created.

r[runtime.windows_subsystem.windows]
The `"windows"` subsystem will run detached from any existing console.

> [!NOTE]
> The `"windows"` subsystem is commonly used by GUI applications that do not want to display a console window on startup.

Source: [`runtime`](https://doc.rust-lang.org/1.100.1/reference/runtime.html#the-windows_subsystem-attribute).
