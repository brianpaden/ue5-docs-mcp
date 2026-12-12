# Get Transform By Name

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/node-reference/ControlRig/GetTransformByName

> Application Version: 5.8

### Description

Get the transform value with supplied subject frame

### Information

|  |  |
| --- | --- |
| Plugin | [LiveLinkControlRig](https://dev.epicgames.com/documentation/unreal-engine/API/PluginIndex/LiveLinkControlRig?application_version=5.8) |
| Category | Live Link |
| Type | [FRigUnit\_LiveLinkGetTransformByName](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/LiveLinkControlRig/FRigUnit_LiveLinkGetTransformByN-?application_version=5.8) |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| SubjectFrame | The frame to receive a transform from | [Subject Frame Handle](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/LiveLinkInterface/FSubjectFrameHandle?application_version=5.8) | () |
| TransformName | The name of the transform to retrieve | [FName](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/FName?application_version=5.8) | None |
| Space | The space to retrieve the transform in | [Rig VMTransform Space](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/RigVM/ERigVMTransformSpace?application_version=5.8) | LocalSpace |

### Outputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Transform | The resulting transform | [Transform](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) |  |
