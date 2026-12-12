# SmoothCurvePoints

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/node-reference/Dataflow/SmoothCurvePoints

> Application Version: 5.8

### Description

SmoothCurvePoints (v1)
Experimental

Smooth the curves for more stable deformation

Input(s) :
Collection - Managed array collection to be used to store data
CurveSelection - Curve selection to focus the guides smoothing spatially
SmoothingFactor - Smoothing factor between 0 and 1

Output(s):
Collection [Passthrough] - Managed array collection to be used to store data

### Information

|  |  |
| --- | --- |
| Module | [HairStrandsDataflow](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/HairStrandsDataflow?application_version=5.8) |
| Category | Groom |
| Type | [FSmoothCurvePointsDataflowNode](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/HairStrandsDataflow/FSmoothCurvePointsDataflowNode?application_version=5.8) |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Collection | Managed array collection to be used to store data | [FManagedArrayCollection](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Chaos/FManagedArrayCollection?application_version=5.8) | () |
| CurveSelection | Curve selection to focus the guides smoothing spatially | [FDataflowCurveSelection](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/DataflowCore/FDataflowCurveSelection?application_version=5.8) | () |
| SmoothingFactor | Smoothing factor between 0 and 1 | [float](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/uLangCore?application_version=5.8) | 0.000000 |

### Outputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Collection | Managed array collection to be used to store data | [FManagedArrayCollection](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Chaos/FManagedArrayCollection?application_version=5.8) |  |
