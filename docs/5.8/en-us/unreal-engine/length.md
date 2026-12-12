# Length

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/node-reference/ControlRig/Length

> Application Version: 5.8

## Length (FRigVMFunction\_MathVectorLength)

Returns the length of the vector

### Information

|  |  |
| --- | --- |
| Plugin | [RigVM](https://dev.epicgames.com/documentation/unreal-engine/API/PluginIndex/RigVM?application_version=5.8) |
| Category | Math|Vector |
| Tags | Size,Magnitude |
| Type | [FRigVMFunction\_MathVectorLength](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/RigVM/FRigVMFunction_MathVectorLength?application_version=5.8) |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Value | The input vector to compute the length for | [Vector](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | (X=0.000000,Y=0.000000,Z=0.000000) |

### Outputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Result | The resulting length of the vector | [float](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/uLangCore?application_version=5.8) |  |

## Length (FRigVMFunction\_StringLength)

Returns the length of a string

### Information

|  |  |
| --- | --- |
| Plugin | [RigVM](https://dev.epicgames.com/documentation/unreal-engine/API/PluginIndex/RigVM?application_version=5.8) |
| Category | Core|String |
| Type | [FRigVMFunction\_StringLength](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/RigVM/FRigVMFunction_StringLength?application_version=5.8) |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Value | The input string to retrieve the length for | [FString](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/FString?application_version=5.8) |  |

### Outputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Length | The resulting length of the input string | [int32](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) |  |
