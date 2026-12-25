# Debugger attributes: the `debugger_visualizer` attribute

## Debugger attributes

r[attributes.debugger]

r[attributes.debugger.intro]
The following [attributes](../attributes.md) are used for enhancing the debugging experience when using third-party debuggers like GDB or WinDbg.

## The `debugger_visualizer` attribute

r[attributes.debugger.debugger_visualizer]

r[attributes.debugger.debugger_visualizer.intro]
The *`debugger_visualizer` [attribute](../attributes.md)* can be used to embed a debugger visualizer file into the debug information. This improves the debugger experience when displaying values.

> [!EXAMPLE]
> 
> ```rust,ignore
> #![debugger_visualizer(natvis_file = "Example.natvis")]
> #![debugger_visualizer(gdb_script_file = "example.py")]
> ```

r[attributes.debugger.debugger_visualizer.syntax]
The `debugger_visualizer` attribute uses the [MetaListNameValueStr](../meta-item-attribute-syntax.md) syntax to specify its inputs. One of the following keys must be specified:

- [`natvis_file`](using-debugger-visualizer-with-natvis.md)
- [`gdb_script_file`](using-debugger-visualizer-with-gdb.md)

r[attributes.debugger.debugger_visualizer.allowed-positions]
The `debugger_visualizer` attribute may only be applied to a [module](../../items/modules.md) or to the crate root.

r[attributes.debugger.debugger_visualizer.duplicates]
The `debugger_visualizer` attribute may be used any number of times on a form. All specified visualizer files will be loaded.

Source: [`debugger`](https://doc.rust-lang.org/1.100.1/reference/attributes/debugger.html).
