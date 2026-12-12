# ResampleCurvePoints

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/node-reference/Dataflow/ResampleCurvePoints

> Application Version: 5.8

### Description

ResampleCurvePoints (v1)
Experimental

Resample the curves with a fixed number of points

Input(s) :
Collection - Managed array collection to be used to store datas
CurveSelection - Curve selection to focus the guides generation spatially
NumPoints - Max number of points (to be able to plug into a variable since enum is not supported in dataflow)

Output(s):
Collection [Passthrough] - Managed array collection to be used to store datas

### Information

|  |  |
| --- | --- |
| Module | [HairStrandsDataflow](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/HairStrandsDataflow?application_version=5.8) |
| Category | Groom |
| Type | [FResampleCurvePointsDataflowNode](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/HairStrandsDataflow/FResampleCurvePointsDataflowNode?application_version=5.8) |

### Parameters

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| bResampleForSimulation | When true, the resampling is done in the context of simulation - Favors power of two point count ( optimized for GPU solvers ) - Extend the begginning of the curve to maintain stiffness | [bool](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | True |
| PointsCount | Max number of points | [EGroomNumPoints](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/HairStrandsDataflow/EGroomNumPoints?application_version=5.8) | Size16 |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Collection | Managed array collection to be used to store datas | [FManagedArrayCollection](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Chaos/FManagedArrayCollection?application_version=5.8) | () |
| CurveSelection | Curve selection to focus the guides generation spatially | [FDataflowCurveSelection](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/DataflowCore/FDataflowCurveSelection?application_version=5.8) | () |
| NumPoints | Max number of points (to be able to plug into a variable since enum is not supported in dataflow) | [int32](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | 16 |

### Outputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Collection | Managed array collection to be used to store datas | [FManagedArrayCollection](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Chaos/FManagedArrayCollection?application_version=5.8) |  |
