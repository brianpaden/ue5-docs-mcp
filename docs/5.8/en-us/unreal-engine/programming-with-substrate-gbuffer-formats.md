# Programming with Substrate GBuffer Formats

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/programming-with-substrate-gbuffer-formats

> Application Version: 5.8

An overview for programmers using Substrates GBuffer formats in their shader code.

Substrate introduces changes on how material data are gathered, processed, stored, and used for lighting. This page provides a quick overview of how the system works for programmers.

From an authoring point of view, a material can continue to use the existing root node’s inputs, or use [Substrate Material Nodes](overview-of-substrate-materials-in-unreal-engine.md#substrate-material-nodes) (Slabs, Operators) and plug them into the root node’s **Front Material** input. Inside a material shader, this is translated by `TEMPLATE_USES_SUBSTRATE==0` in the former case, `TEMPLATE_USES_SUBSTRATE==1` in the latter case.

When using deferred lighting, the material data is stored into an intermediate storage, called **GBuffer**. Substrate comes with two GBuffer storage modes:

- **Blendable GBuffer:** This is similar to the existing GBuffer storage format.
- **Adaptive GBuffer:** This storage is changed into a bitstream of data, whose format changes from pixel to pixel.

This GBuffer format is configured in the project settings and depends on whether the intended target platform supports Adaptive GBuffer or not.

> [!NOTE]
> For more information on GBuffer and its usage with Substrate, see the “GBuffer” section of the [Substrate Materials Overview.](overview-of-substrate-materials-in-unreal-engine.md)

## Scene Texture Data

Scene texture data continues to be queried with `SceneTextureLookup()` for both **Blendable GBuffer** and **Adaptive GBuffer** formats. When using Adaptive GBuffer, this function will only return the first closure data.

## Global Shader

When data needs to be accessed in a global shader, in deferred rendering (for example, for lighting purposes), you need to declare and bind the Substrate global parameter like this:

**Declaration**

```cpp
class FMyGlobasShaderCS : public FGlobalShader
{
  DECLARE_SHADER_TYPE(FMyGlobasShaderCS, Global)
  SHADER_USE_PARAMETER_STRUCT(FMyGlobasShaderCS, FGlobalShader);
  using FPermutationDomain = TShaderPermutationDomain<>;
  BEGIN_SHADER_PARAMETER_STRUCT(FParameters, )
   ...
   SHADER_PARAMETER_RDG_UNIFORM_BUFFER(FSubstrateGlobalUniformParameters, Substrate)
   ...
  END_SHADER_PARAMETER_STRUCT()
```

<!-- truncated: 10 of 11 lines --> — see [source](programming-with-substrate-gbuffer-formats.md)

**Shader Parameter Binding**

```cpp
FMyGlobasShaderCS::FParameters PassParameters;
PassParameters.Substrate = Substrate::BindSubstrateGlobalUniformParameters(View);
```

In the shader, both Blendable and Adaptive GBuffer formats need to be handled.

> [!NOTE]
> A better abstraction is planned for a future release to ease maintenance.

```cpp
#if SUBSTRATE_LOAD_FROM_MATERIALCONTAINER
// For Adaptive GBuffer
FSubstrateAddressing Addressing = GetSubstratePixelDataByteOffset(PixelPos, uint2(View.BufferSizeAndInvSize.xy), Substrate.MaxBytesPerPixel);
FSubstratePixelHeader Header = UnpackSubstrateHeaderIn(Substrate.MaterialTextureArray, Addressing, Substrate.TopLayerTexture);
#else
// For Blendable GBuffer
FSubstrateGBufferBSDF Data = SubstrateReadGBufferBSDF(GetScreenSpaceDataUint(PixelPos));
#endif
```

<!-- truncated: 8 of 22 lines --> — see [source](programming-with-substrate-gbuffer-formats.md)

## Material Shader

In a material shader, if the material has its **Front Material** input plugged in, `TEMPLATE_USES_SUBSTRATE==1` will be defined, and the closure data can be processed and retrieved like this:

```cpp
// Initialise a Substrate header with normal in registers
FSubstrateData SubstrateData = PixelMaterialInputs.GetFrontSubstrateData();
FSubstratePixelHeader Header = MaterialParameters.GetFrontSubstrateHeader();
Header.IrradianceAO.MaterialAO = GetMaterialAmbientOcclusion(PixelMaterialInputs);

if (Header.SubstrateTree.BSDFCount > 0)
{
   FSubstrateIntegrationSettings Settings = InitSubstrateIntegrationSettings(false, true, 0, false);
   float3 TotalTransmittancePreCoverage = 0;
   Header.SubstrateUpdateTree(SubstrateData, V, Settings, TotalCoverage, TotalTransmittancePreCoverage);
```

<!-- truncated: 10 of 23 lines --> — see [source](programming-with-substrate-gbuffer-formats.md)

For materials not using Substrate nodes, such as the legacy root node inputs, TEMPLATE\_USES\_SUBSTRATE==0 will be defined and the data can be retrieved as usual like this:

```cpp
float3 BaseColor = GetMaterialBaseColor(PixelMaterialInputs);
float Metallic = GetMaterialMetallic(PixelMaterialInputs);
...
```

## Material Properties

Once a BSDFContext has been retrieved (see code above), you can access the closure data like this:

```cpp
SLAB_DIFFUSEALBEDO(BSDFContext.BSDF)
SLAB_F0(BSDFContext.BSDF);
SLAB_ROUGHNESS(BSDFContext.BSDF)
```

## Lighting Evaluation

For evaluating a particular light with **deferred lighting**, the following function can be used, located in `Substrate\SubstrateDeferredLighting.ush`:

```cpp
FSubstrateDeferredLighting SubstrateDeferredLighting(...)
```

For evaluating the entire lighting in **forward rendering**, the following function can be used located in `Substrate\SubstrateForwardLighting.ush`:

```cpp
float3 SubstrateForwardLighting(...)
```

Additionally, two useful functions for evaluation respectively analytical lights and environment lighting, located in `Substrate/SubstrateEvaluation.ush`:

```cpp
// Analytical lighting
FSubstrateEvaluateResult SubstrateEvaluateBSDFCommon(...);

// Environment lighting
FSubstrateEnvLightResult SubstrateEvaluateForEnvLight(...);
```

## Shader Files

Here is a list of commonly used shader files:

> [!NOTE]
> The current shader API is subject to change in future releases.

| Shader Files | Description |
| --- | --- |
| `Substrate/Substrate.ush` | Contains Substrate’s core data structs, data accessors, as well as data reading for Adaptive GBuffer. |
| `Substrate/SubstrateRead.ush` | Contains reading / unpacking logic for Blendable GBuffer data. |
| `Substrate/SubstrateEvaluation.ush` | Contains main shading evaluation logic for analytical light and environment light. |
| `Substrate/SubstrateDeferredLighting.ush` | Contains shading evaluation for the deferred lighting path. |
| `Substrate/SubstrateForwardLighting.ush` | Contains the shading evaluation for forward lighting path. |

## Additional Resources

- Technical presentation of Substrate: [Siggraph 2023 - Unreal Engine Substrate: Authoring Materials That Matter](https://advances.realtimerendering.com/s2023/2023%20Siggraph%20-%20Substrate.pdf)
- Authoring presentation of Substrate: Unreal Fest 2025 Stockholm - Everything You Wanted to Know About Substrate
