# TransferSkinWeights

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/node-reference/Dataflow/TransferSkinWeights

> Application Version: 5.8

### Description

TransferSkinWeights (v1)

Transfer the skinning weights set on a skeletal mesh to the simulation and/or render mesh stored in the cloth collection.

Input(s) :
SkeletalMesh - The skeletal mesh to transfer the skin weights from.
SimCollection - The collection containing the sim mesh to use when the Render Mesh Transfer Source is set to Collection/Sim Collection. When this input isn't connected, the Collection input is used instead.
LodIndex - The skeletal mesh LOD to transfer the skin weights from.

### Information

|  |  |
| --- | --- |
| Plugin | [ChaosClothAssetDataflowNodes](https://dev.epicgames.com/documentation/unreal-engine/API/PluginIndex/ChaosClothAssetDataflowNodes?application_version=5.8) |
| Category | Cloth |
| Tags | Cloth Transfer Skin Weights |
| Type | [FChaosClothAssetTransferSkinWeightsNode](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ChaosClothAssetDataflowNodes/FChaosClothAssetTransferSkinWeig-?application_version=5.8) |

### Parameters

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| TargetMeshType | The type of cloth mesh the skeletal mesh transfer will be applied to, simulation, render mesh, or both. | [EChaosClothAssetTransferTargetMeshType](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ChaosClothAssetDataflowNodes/EChaosClothAssetTransferTargetMe-?application_version=5.8) | All |
| SimMeshSourceTypeHint | For the sim mesh, simulation mesh transfers always use the specified skeletal mesh. | [FString](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/FString?application_version=5.8) | Skeletal Mesh |
| RenderMeshSourceType | For the render mesh, choose which source to use, either the default or specified simulation mesh or the specified skeletal mesh. | [EChaosClothAssetTransferRenderMeshSource](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ChaosClothAssetDataflowNodes/EChaosClothAssetTransferRenderMe-?application_version=5.8) | SimulationMesh |
| Transform | The relative transform between the skeletal mesh and the cloth asset. | [FTransform](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | (Rotation=(X=0.000000,Y=0.000000,Z=0.000000,W=1.000000),Translation=(X=0.000000,Y=0.000000,Z=0.000000),Scale3D=(X=1.000000,Y=1.000000,Z=1.000000)) |
| TransferMethodHint | Algorithm used for the transfer method. When the Render Mesh Transfer Source is set to use the sim mesh from the Collection/Sim Collection input, only the ClosestPointOnSurface method is available. | [FString](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/FString?application_version=5.8) | Closest Point On Surface |
| TransferMethod | Algorithm used for the transfer method. Use the simple ClosestPointOnSurface method or the more complex InpaintWeights method for better results. Note: When using the simulation mesh as source for the render mesh transfer, the algorithm will always be the ClosestPointOnSurface method, whatever this setting is. | [EChaosClothAssetTransferSkinWeightsMethod](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ChaosClothAssetDataflowNodes/EChaosClothAsset-_4?application_version=5.8) | InpaintWeights |
| RadiusPercentage | Percentage of the bounding box diagonal of the simulation mesh to use as search radius for the InpaintWeights method. All points outside of the search radius will be ignored. When set to a negative value (e.g. -1), all points will be considered. | double | 0.050000 |
| NormalThreshold | Maximum angle difference (in degrees) between the target and source point normals to be considered a match for the InpaintWeights method. If set to a negative value (e.g. -1), normals will be ignored. | double | 30.000000 |
| LayeredMeshSupport | If true, when the closest point doesn't pass the normal threshold test, will try again with a flipped normal. This helps with layered meshes where the "inner" and "outer" layers are close to each other but whose normals are pointing in the opposite directions. | [bool](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | True |
| NumSmoothingIterations | The number of smoothing iterations applied to the vertices whose weights were automatically computed. | [int32](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | 10 |
| SmoothingStrength | The smoothing strength of each smoothing iteration. | [float](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/uLangCore?application_version=5.8) | 0.100000 |
| InpaintMask | Optional mask where a non-zero value indicates that we want the skinning weights for the vertex to be computed automatically instead of it being copied over from the source mesh. | [FChaosClothAssetWeightedValueNonAnimatableNoLowHighRange](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ChaosClothAssetDataflowNodes/FChaosClothAsset-_44?application_version=5.8) | (WeightMap="InpaintMask") |
| MaxNumInfluences | The maximum number of bones that will influence each vertex. | [EChaosClothAssetMaxNumInfluences](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ChaosClothAssetDataflowNodes/EChaosClothAssetMaxNumInfluences?application_version=5.8) | Eight |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Collection |  | [FManagedArrayCollection](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Chaos/FManagedArrayCollection?application_version=5.8) | () |
| SkeletalMesh | The skeletal mesh to transfer the skin weights from. | [TObjectPtr](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/TObjectPtr?application_version=5.8)<[USkeletalMesh](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Engine/USkeletalMesh?application_version=5.8)> | None |
| LodIndex | The skeletal mesh LOD to transfer the skin weights from. | [int32](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | 0 |
| SimCollection | The collection containing the sim mesh to use when the Render Mesh Transfer Source is set to Collection/Sim Collection. When this input isn't connected, the Collection input is used instead. | [FManagedArrayCollection](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Chaos/FManagedArrayCollection?application_version=5.8) | () |

### Outputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Collection |  | [FManagedArrayCollection](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Chaos/FManagedArrayCollection?application_version=5.8) |  |
