# Tiling Sampler

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/node-reference/Dataflow/TilingSampler

> Application Version: 5.8

### Description

Tiling Sampler (v1)

TilingSampler
Input(s) : Float or Vector Sampler
Output(s): Same type of sampler as the input outputting the tiled values

Input(s) :
Sampler - Input for Tiling
Offset - Tile offset (min point of the tile)
TileSize - Tile size

Output(s):
Sampler [Passthrough] - Input for Tiling

### Information

|  |  |
| --- | --- |
| Module | [DataflowNodes](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/DataflowNodes?application_version=5.8) |
| Category | Samplers |
| Type | FDataflowTilingSamplerNode |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Sampler | Input for Tiling | [FDataflowSamplerTypes](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/DataflowNodes/FDataflowSamplerTypes?application_version=5.8) | (Value=()) |
| Offset | Tile offset (min point of the tile) | [FVector](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | (X=0.000000,Y=0.000000,Z=0.000000) |
| TileSize | Tile size | [FVector](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | (X=50.000000,Y=50.000000,Z=50.000000) |

### Outputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Sampler | Input for Tiling | [FDataflowSamplerTypes](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/DataflowNodes/FDataflowSamplerTypes?application_version=5.8) |  |
