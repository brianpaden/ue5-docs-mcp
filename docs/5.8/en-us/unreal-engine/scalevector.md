# ScaleVector

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/node-reference/Dataflow/ScaleVector

> Application Version: 5.8

### Description

ScaleVector (v1)

Scale a vector by a scalar : Scaled = (V \* Scale)

Input(s) :
V - Vector to scale
Scale - Scale factor

Output(s):
Scaled - Scaled vector : Scaled=(V \* Scale)

### Information

|  |  |
| --- | --- |
| Module | [DataflowCore](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/DataflowCore?application_version=5.8) |
| Category | Math|Vectors |
| Tags | Scalar Float Double |
| Type | FDataflowVectorScaleNode |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| V | Vector to scale | [FDataflowVectorTypes](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/DataflowCore/FDataflowVectorTypes?application_version=5.8) | (Value=(X=0.000000,Y=0.000000,Z=0.000000,W=0.000000)) |
| Scale | Scale factor | [FDataflowNumericTypes](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/DataflowCore/FDataflowNumericTypes?application_version=5.8) | (Value=1.000000) |

### Outputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Scaled | Scaled vector : Scaled=(V \* Scale) | [FDataflowVectorTypes](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/DataflowCore/FDataflowVectorTypes?application_version=5.8) |  |
