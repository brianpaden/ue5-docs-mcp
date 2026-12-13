# Static Mesh Morph Targets

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/static-mesh-morph-targets-in-unreal-engine

> Application Version: 5.8

Deforming a StaticMesh using morph targets and WorldPositionOffset.

**Morph Targets** provide a way to deform a mesh from its base form towards a *target* form. Generally, these are used with SkeletalMeshes as part of the Animation system; however, using the `StaticMeshMorpher.ms` maxscript and the **StaticMeshMorphTarget** [Material Function](designing-visuals-rendering-and-graphics/materials/material-functions), StaticMeshes also have the ability to be setup for deformation using morph targets.

This method performs the deformation by using multiple UV channels, vertex colors, and the WorldPositionOffset. The offsets of the vertices for each morph target are stored as vertex colors in a UV channel. The StaticMeshMorphTarget Material Function then extracts these and makes them available within the Material. By passing them to the WorldPositionOffset input of the material, the vertices of the mesh can be transformed to the positions of the vertices in the morph target.

## Script Setup and Installation

The `StaticMeshMorpher.ms` maxscript is located in your build at `UE/Engine/Extras/FX_tools/3DSMax2012_x64/`.

**To run the** `StaticMeshMorpher.ms` **maxscript:**

1. In 3dsMax, in the **MAXScript** menu choose **Run Script...**.
2. Navigate to the location of the `StaticMeshMorpher.ms` maxscript in your build and open it.
3. The script's interface is displayed and ready to be used.

> [!TIP]
> The script can also be bound to a key combination or added to a custom menu to make running it faster and easier.

## Creating Morph Targets

Morph targets require multiple instances of the same mesh with their vertices transformed. For example,
a melting ball of ice could have three forms:

|   |   |   |
| --- | --- | --- |
| ![Game Model](https://dev.epicgames.com/community/api/documentation/image/a0eda069-77b5-4b45-8476-e8d7a3bc33ef) | ![Morph target 1](https://dev.epicgames.com/community/api/documentation/image/f8f57b8d-9707-4a4f-8595-c56d2ada1d9b) | ![Morph target 1](https://dev.epicgames.com/community/api/documentation/image/82cced40-4c6f-4116-80eb-4293e3f46b8a) |
| Game Model | Morph Target 1 | Morph Target 2 |

The morph targets are packed into UV channels 2 and 3 (assuming two morph targets are being packed),
and the normals for morph target 1 can also be stored in the mesh's vertex colors if desired.

**To pack morph targets:**

1. Press the button and then select the game model mesh in the scene. ![Game Mesh Selected](https://dev.epicgames.com/community/api/documentation/image/f5a6d810-8bed-4b90-9960-109a5b1851cf)
2. Press the button and then select the mesh for the first morph target in the scene. ![Morph Target 2 Selected](https://dev.epicgames.com/community/api/documentation/image/eef89cc3-cc91-46bd-b957-a7615a1cf63d)
3. Repeat the process above for the second morph target in the scene, if one exists. ![Morph Target 2 Selected](https://dev.epicgames.com/community/api/documentation/image/26a4a6ca-0cc8-4254-a911-9457b25182ba)
4. Check the **Store Morph 1 Normals** checkbox if desired.
5. Press the button to begin the process of packing the morph targets into the UV channels. ![Morph Packing Progress](https://dev.epicgames.com/community/api/documentation/image/08aae497-0392-40bd-987b-0e2e64bd7400)
6. The mesh can be exported from 3dsMax and imported into Unreal Engine normally. See for details on this process.

## Material Setup

The *StaticMeshMorphTargets* function provides access to the morph targets and normals inside the *Material* applied to the *StaticMesh*. This function has two outputs corresponding to the two morph targets and one output for the normals. The morph target outputs provide values that can be plugged into the WorldPositionOffset input channel of the *Material* node, while the normal output, as you might expect, can be connected to the *Normal* input channel of the *Material* node.

In order to allow for *morphing* between the base mesh and the morph targets, one or more *LinearInterpolate* expressions are used with a single *ScalarParameter* driving the Alpha input. This allows the morph targets to be driven at runtime by gameplay code or Sequencer.

An example setup (only the morph network) is shown here:

![Image](https://dev.epicgames.com/community/api/documentation/image/25a5627a-fc8f-4e86-ba76-db61ca72bc20)

The result as the *Time* parameter in the network above goes from 0 to 1 is shown below:

![Image](https://dev.epicgames.com/community/api/documentation/image/682388cd-2ed0-486d-bc4f-809fdd1dd033)
