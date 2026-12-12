# TransferMeshAttributes

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/node-reference/Dataflow/TransferMeshAttributes

> Application Version: 5.8

### Description

TransferMeshAttributes (v1)
Experimental

Dataflow node that transfers mesh attributes (skin weights, morph targets, polygroups, triangle labels)
from SourceMesh onto Mesh using the UE::Geometry::FTransferAttributes operator.
Attributes to transfer are configured via the AttributeProxies instanced-struct array.

@note This node is experimental and its interface may change without notice.

Input(s) :
Mesh [Intrinsic] - The destination mesh modified in-place during evaluation.
SourceMesh - The source mesh whose attributes are sampled during transfer.

Output(s):
Mesh [Passthrough] - The destination mesh modified in-place during evaluation.

### Information

|  |  |
| --- | --- |
| Module | [DataflowNodes](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/DataflowNodes?application_version=5.8) |
| Category | General |
| Tags | Transfer Mesh Attributes |
| Type | [FTransferMeshAttributesDataflowNode](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/DataflowNodes/FTransferMeshAttributesDataflowN-?application_version=5.8) |

### Parameters

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| All | Adds all available proxies for transfer. | [FDataflowFunctionProperty](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/DataflowCore/FDataflowFunctionProperty?application_version=5.8) | () |
| None | Removes all proxies. | [FDataflowFunctionProperty](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/DataflowCore/FDataflowFunctionProperty?application_version=5.8) | () |
| AttributeProxies | Attribute proxies descriptors that determines which attributes are transferred and how. | [TArray](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/TArray?application_version=5.8) |  |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Mesh | The destination mesh modified in-place during evaluation. | [TObjectPtr](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/TObjectPtr?application_version=5.8)<[UDataflowMesh](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/DataflowEngine/UDataflowMesh?application_version=5.8)> | None |
| SourceMesh | The source mesh whose attributes are sampled during transfer. | [TObjectPtr](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/TObjectPtr?application_version=5.8)<[UDataflowMesh](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/DataflowEngine/UDataflowMesh?application_version=5.8)> | None |

### Outputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Mesh | The destination mesh modified in-place during evaluation. | [TObjectPtr](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/TObjectPtr?application_version=5.8)<[UDataflowMesh](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/DataflowEngine/UDataflowMesh?application_version=5.8)> |  |
