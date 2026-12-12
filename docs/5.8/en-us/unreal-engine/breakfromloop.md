# Break From Loop

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/node-reference/ControlRig/BreakFromLoop

> Application Version: 5.8

### Description

Breaks out of the enclosing For Loop or For Each loop at the end of
the current iteration. When executed, it sets the enclosing loop's
BlockToRun to "Completed", causing the loop to skip remaining
iterations and proceed to its Completed branch.

Must be placed inside a loop body; the compiler will emit an error
if this node is used outside a loop scope.

### Information

|  |  |
| --- | --- |
| Plugin | [RigVM](https://dev.epicgames.com/documentation/unreal-engine/API/PluginIndex/RigVM?application_version=5.8) |
| Category | Execution |
| Tags | Break,Stop,Exit,Loop |
| Type | [FRigVMFunction\_BreakFromLoop](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/RigVM/FRigVMFunction_BreakFromLoop?application_version=5.8) |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| ExecuteContext | Input-only execution pin — no output execution since the compiler emits a JumpForward after this node, making any downstream nodes dead code. | [Execute Context](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/RigVM/FRigVMExecuteContext?application_version=5.8) |  |
