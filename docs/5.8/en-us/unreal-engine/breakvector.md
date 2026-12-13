# BreakVector

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/breakvector

> Application Version: 5.8

2 nodes with name BreakVector

## BreakVector (FDataflowVectorBreakNode)

BreakVector (v1)

Break a vector in 4 components
if the input vector is of a lower dimension than 4, the remaining components will be set to zero

Input(s) :
V - Vector to break into components

Output(s):
X - X component
Y - Y component
Z - Z component
W - W component

### Information

|  |  |
| --- | --- |
| Module | [DataflowCore](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/DataflowCore?application_version=5.8) |
| Category | Math|Vectors |
| Tags | Expand Split X Y Z W Components |
| Type | FDataflowVectorBreakNode |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| V | Vector to break into components | [FDataflowVectorTypes](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/DataflowCore/FDataflowVectorTypes?application_version=5.8) | (Value=(X=0.000000,Y=0.000000,Z=0.000000,W=0.000000)) |

### Outputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| X | X component | [FDataflowNumericTypes](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/DataflowCore/FDataflowNumericTypes?application_version=5.8) |  |
| Y | Y component | [FDataflowNumericTypes](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/DataflowCore/FDataflowNumericTypes?application_version=5.8) |  |
| Z | Z component | [FDataflowNumericTypes](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/DataflowCore/FDataflowNumericTypes?application_version=5.8) |  |
| W | W component | [FDataflowNumericTypes](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/DataflowCore/FDataflowNumericTypes?application_version=5.8) |  |

## BreakVector (FExpandVectorDataflowNode)

BreakVector (v1)

Expands a Vector into X, Y, Z components

### Information

|  |  |
| --- | --- |
| Module | [GeometryCollectionNodes](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/GeometryCollectionNodes?application_version=5.8) |
| Category | Utilities|Vector |
| Tags | Expand X Y Z |
| Type | [FExpandVectorDataflowNode](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/GeometryCollectionNodes/FExpandVectorDataflowNode?application_version=5.8) |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Vector |  | [FVector](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | (X=0.000000,Y=0.000000,Z=0.000000) |

### Outputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| X |  | [float](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/uLangCore?application_version=5.8) |  |
| Y |  | [float](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/uLangCore?application_version=5.8) |  |
| Z |  | [float](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/uLangCore?application_version=5.8) |  |
