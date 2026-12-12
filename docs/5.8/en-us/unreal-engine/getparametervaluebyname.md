# Get Parameter Value By Name

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/node-reference/ControlRig/GetParameterValueByName

> Application Version: 5.8

### Description

Get the parameter value with supplied subject frame

### Information

|  |  |
| --- | --- |
| Plugin | [LiveLinkControlRig](https://dev.epicgames.com/documentation/unreal-engine/API/PluginIndex/LiveLinkControlRig?application_version=5.8) |
| Category | Live Link |
| Type | [FRigUnit\_LiveLinkGetParameterValueByName](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/LiveLinkControlRig/FRigUnit_LiveLinkGetParameterVal-?application_version=5.8) |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| SubjectFrame | The frame to retrieve the parameter from | [Subject Frame Handle](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/LiveLinkInterface/FSubjectFrameHandle?application_version=5.8) | () |
| ParameterName | The name of the parameter to retrieve | [FName](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/FName?application_version=5.8) | None |

### Outputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Value | The resulting value of the parameter | [float](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/uLangCore?application_version=5.8) |  |
