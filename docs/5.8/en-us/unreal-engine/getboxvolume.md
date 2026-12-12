# Get Box Volume

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/node-reference/ControlRig/GetBoxVolume

> Application Version: 5.8

### Description

Returns the volume of a given box

### Information

|  |  |
| --- | --- |
| Plugin | [RigVM](https://dev.epicgames.com/documentation/unreal-engine/API/PluginIndex/RigVM?application_version=5.8) |
| Category | Math|Box |
| Tags | Bbox,BoundingBox |
| Type | [FRigVMFunction\_MathBoxGetVolume](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/RigVM/FRigVMFunction_MathBoxGetVolume?application_version=5.8) |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Box | The box to retrieve the volume for | [Box](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | (Min=(X=0.000000,Y=0.000000,Z=0.000000),Max=(X=0.000000,Y=0.000000,Z=0.000000),IsValid=False) |

### Outputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Volume | The volume of the box | [float](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/uLangCore?application_version=5.8) |  |
