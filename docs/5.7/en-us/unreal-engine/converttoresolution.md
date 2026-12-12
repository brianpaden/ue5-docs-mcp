# ConvertToResolution

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/node-reference/Dataflow/ConvertToResolution

> Application Version: 5.8

### Description

ConvertToResolution (v1)

Convert a numeric value into a resolution

Input(s) :
Value - Arbitrary value to convert to a image resolution type

Output(s):
Resolution - Output resolution

### Information

|  |  |
| --- | --- |
| Module | [DataflowCore](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/DataflowCore?application_version=5.8) |
| Category | Image |
| Type | FDataflowConvertToResolutionNode |

### Parameters

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Method | Method to use to match the resolution | EDataflowConvertToResolutionMethod | UseClosest |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Value | Arbitrary value to convert to a image resolution type | [FDataflowNumericTypes](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/DataflowCore/FDataflowNumericTypes?application_version=5.8) | (Value=0.000000) |

### Outputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Resolution | Output resolution | [EDataflowImageResolution](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/DataflowCore/EDataflowImageResolution?application_version=5.8) |  |
