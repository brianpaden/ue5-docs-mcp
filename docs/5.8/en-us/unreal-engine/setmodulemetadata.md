# Set Module Metadata

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/node-reference/ControlRig/SetModuleMetadata

> Application Version: 5.8

### Description

Sets metadata on the module

### Information

|  |  |
| --- | --- |
| Plugin | [ControlRig](https://dev.epicgames.com/documentation/unreal-engine/API/PluginIndex/ControlRig?application_version=5.8) |
| Category | Hierarchy |
| Type | [FRigDispatch\_SetModuleMetadata](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ControlRig/FRigDispatch_SetModuleMetadata?application_version=5.8) |

### IO

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| ExecuteContext | This pin is used to chain multiple mutable units together | [Execute Context](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/RigVM/FRigVMExecuteContext?application_version=5.8) |  |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Name | The name of the metadata | [FName](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/FName?application_version=5.8) | None |
| NameSpace | Defines in which namespace the metadata will be looked up | [Rig Meta Data Name Space](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ControlRig/ERigMetaDataNameSpace?application_version=5.8) | Self |
| Value | The value to get / set | [Wildcard](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/RigVM/FRigVMUnknownType?application_version=5.8) |  |

### Outputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Success | Returns true if the metadata was successfully stored | [bool](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) |  |
