# Rules live in a plain C# library that does not reference Godot

The look of the game was undecided when this was written (see 0005), but the rules were not. We put every rule in a plain .NET library and let Godot 4.8 only display state and forward input. Tests and economy simulations then run without the engine, and any GUI can sit on top. GDScript would have worked with the standard Godot build and less setup, but it has no operator overloading for big numbers and needs the engine running for tests.

## Consequences

Development needs the .NET build of Godot, not the standard one.
