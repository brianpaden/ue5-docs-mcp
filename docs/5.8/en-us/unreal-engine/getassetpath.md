# GetAssetPath

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/node-reference/Dataflow/GetAssetPath

> Application Version: 5.8

### Description

GetAssetPath (v1)

Get the path from an asset
If no asset is specified via the input or in the properties the asset bound to the dataflow will be used

Input(s) :
Asset - Asset to get the path from

### Information

|  |  |
| --- | --- |
| Module | [DataflowEngine](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/DataflowEngine?application_version=5.8) |
| Category | Path |
| Tags | UObject Folder Name String |
| Type | FDataflowGetAssetPathNode |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Asset | Asset to get the path from | [FDataflowUObjectConvertibleTypes](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/DataflowCore/FDataflowUObjectConvertibleTypes?application_version=5.8) | (Value=None) |

### Outputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Path |  | [FString](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/FString?application_version=5.8) |  |
