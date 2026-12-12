# Get Basic Live Link Data

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/node-reference/ControlRig/GetBasicLiveLinkData

> Application Version: 5.8

### Description

Evaluate current Live Link Basic float property data associated with supplied subject

### Information

|  |  |
| --- | --- |
| Plugin | [LiveLinkControlRig](https://dev.epicgames.com/documentation/unreal-engine/API/PluginIndex/LiveLinkControlRig?application_version=5.8) |
| Category | Live Link |
| Type | [FRigUnit\_LiveLinkEvaluateBasicValue](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/LiveLinkControlRig/FRigUnit_LiveLinkEvaluateBasicVa-?application_version=5.8) |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| SubjectName | The name of the subject to evaluate | [FName](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/FName?application_version=5.8) | None |
| PropertyName | The name of the property to evaluate | [FName](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/FName?application_version=5.8) | None |

### Outputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Value | The resulting value of the evaluated property | [float](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/uLangCore?application_version=5.8) |  |
