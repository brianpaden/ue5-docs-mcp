# TransferLinearSkinWeights

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/node-reference/Dataflow/TransferLinearSkinWeights

> Application Version: 5.8

### Description

TransferLinearSkinWeights (v1)
Experimental

Build the curves skinning by transferring the indices weights from a skelmesh geometry

Input(s) :
Collection - Managed array collection to be used to store datas
VertexSelection - Vertex selection to focus the geometry transfer spatially
SkeletalMesh - SkeletalMesh used to transfer the skinning weights. Will be stored onto the groom asset
LODIndex - LOD used to transfer the weights
RelativeTransform - The relative transform between the skeletal mesh and the groom asset.

Output(s):
Collection [Passthrough] - Managed array collection to be used to store datas
BoneIndicesKey - Bone indices key to be used in other nodes if necessary
BoneWeightsKey - Bone weights key to be used in other nodes if necessary

### Information

|  |  |
| --- | --- |
| Module | [HairStrandsDataflow](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/HairStrandsDataflow?application_version=5.8) |
| Category | Groom |
| Type | [FTransferGeometrySkinWeightsDataflowNode](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/HairStrandsDataflow/FTransferGeometrySkinWeightsData-?application_version=5.8) |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Collection | Managed array collection to be used to store datas | [FManagedArrayCollection](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Chaos/FManagedArrayCollection?application_version=5.8) | () |
| VertexSelection | Vertex selection to focus the geometry transfer spatially | [FDataflowVertexSelection](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/DataflowCore/FDataflowVertexSelection?application_version=5.8) | () |
| SkeletalMesh | SkeletalMesh used to transfer the skinning weights. Will be stored onto the groom asset | [TObjectPtr](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/TObjectPtr?application_version=5.8)<[USkeletalMesh](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Engine/USkeletalMesh?application_version=5.8)> | None |
| LODIndex | LOD used to transfer the weights | [int32](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | 0 |
| RelativeTransform | The relative transform between the skeletal mesh and the groom asset. | [FTransform](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | (Rotation=(X=0.000000,Y=0.000000,Z=0.000000,W=1.000000),Translation=(X=0.000000,Y=0.000000,Z=0.000000),Scale3D=(X=1.000000,Y=1.000000,Z=1.000000)) |

### Outputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Collection | Managed array collection to be used to store datas | [FManagedArrayCollection](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Chaos/FManagedArrayCollection?application_version=5.8) |  |
| BoneIndicesKey | Bone indices key to be used in other nodes if necessary | [FCollectionAttributeKey](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/DataflowEnginePlugin/FCollectionAttributeKey?application_version=5.8) |  |
| BoneWeightsKey | Bone weights key to be used in other nodes if necessary | [FCollectionAttributeKey](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/DataflowEnginePlugin/FCollectionAttributeKey?application_version=5.8) |  |
