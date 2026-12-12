# SelectFloatArrayIndicesInRange

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/node-reference/Dataflow/SelectFloatArrayIndicesInRange

> Application Version: 5.8

### Description

SelectFloatArrayIndicesInRange (v1)

Selects indices of a float array by range

Input(s) :
Values - GeometryCollection for the selection

Output(s):
Indices - Indices of float Values matching the specified range

### Information

|  |  |
| --- | --- |
| Module | [GeometryCollectionNodes](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/GeometryCollectionNodes?application_version=5.8) |
| Category | GeometryCollection|Selection|Array |
| Type | [FSelectFloatArrayIndicesInRangeDataflowNode](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/GeometryCollectionNodes/FSelectFloatArrayIndicesInRangeD-?application_version=5.8) |

### Parameters

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Min | Minimum value for the selection | [float](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/uLangCore?application_version=5.8) | 0.000000 |
| Max | Maximum value for the selection | [float](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/uLangCore?application_version=5.8) | 1000.000000 |
| RangeSetting | Values for the selection has to be inside or outside [Min, Max] range | [ERangeSettingEnum](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/GeometryCollectionNodes/ERangeSettingEnum?application_version=5.8) | Dataflow\_RangeSetting\_InsideRange |
| bInclusive | If true then range includes Min and Max values | [bool](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | True |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Values | GeometryCollection for the selection | [TArray](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/TArray?application_version=5.8)<[float](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/uLangCore?application_version=5.8)> |  |
| Min | Minimum value for the selection | [float](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/uLangCore?application_version=5.8) | 0.000000 |
| Max | Maximum value for the selection | [float](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/uLangCore?application_version=5.8) | 1000.000000 |

### Outputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Indices | Indices of float Values matching the specified range | [TArray](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/TArray?application_version=5.8)<[int32](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8)> |  |
