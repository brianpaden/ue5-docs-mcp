# Run Once

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/node-reference/ControlRig/RunOnce

> Application Version: 5.8

### Description

Executes the Once branch only once

### Information

|  |  |
| --- | --- |
| Plugin | [RigVM](https://dev.epicgames.com/documentation/unreal-engine/API/PluginIndex/RigVM?application_version=5.8) |
| Category | Execution |
| Tags | Branch,if |
| Type | [FRigVMFunction\_ControlFlowRunOnce](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/RigVM/FRigVMFunction_ControlFlowRunOnc-?application_version=5.8) |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| ExecuteContext | The input execution pin to hook up to the graph | [Execute Context](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/RigVM/FRigVMExecuteContext?application_version=5.8) |  |

### Outputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Once | The branch to run once | [Execute Context](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/RigVM/FRigVMExecuteContext?application_version=5.8) |  |
| Completed | The execute flow to run every frame | [Execute Context](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/RigVM/FRigVMExecuteContext?application_version=5.8) |  |
