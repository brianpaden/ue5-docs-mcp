# GetGeometryCollectionSources

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/node-reference/Dataflow/GetGeometryCollectionSources

> Application Version: 5.8

### Description

GetGeometryCollectionSources (v1)

Get the list of the original mesh information used to create a specific geometryc collection asset
each entry contains a mesh, a transform and a list of override materials

Input(s) :
Asset - Asset to get geometry sources from

Output(s):
Sources - array of geometry sources

### Information

|  |  |
| --- | --- |
| Module | [GeometryCollectionNodes](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/GeometryCollectionNodes?application_version=5.8) |
| Category | GeometryCollection|Asset |
| Type | [FGetGeometryCollectionSourcesDataflowNode](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/GeometryCollectionNodes/FGetGeometryCollectionSourcesDat-?application_version=5.8) |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Asset | Asset to get geometry sources from | [TObjectPtr](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/TObjectPtr?application_version=5.8)<[UGeometryCollection](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/GeometryCollectionEngine/UGeometryCollection?application_version=5.8)> | None |

### Outputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Sources | array of geometry sources | [TArray](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/TArray?application_version=5.8)<[FGeometryCollectionSource](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/GeometryCollectionEngine/FGeometryCollectionSource?application_version=5.8)> |  |
