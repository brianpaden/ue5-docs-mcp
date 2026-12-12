# Material Expressions Reference

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/unreal-engine-material-expressions-reference

> Application Version: 5.8

This page is a reference index for all **Material expression** nodes available in the [Material Editor](https://dev.epicgames.com/documentation/unreal-engine/unreal-engine-material-editor-user-guide?application_version=5.8). Material Expressions are the building blocks for creating fully functional Materials in Unreal Engine.

Each Material expression is a self-contained black box that either outputs a set of one or more specific values, or performs a single operation on one or more inputs and then outputs the results of that operation.

## Parameters

Certain Material expressions are parameters, meaning you can modify their values (dynamically during runtime in some cases) in a [Material Instance](https://dev.epicgames.com/documentation/unreal-engine/instanced-materials-in-unreal-engine?application_version=5.8) of the base material containing the parameter.

You should assign all parameters a unique name using the **Parameter Name** details property. This name is used to identify each specific parameter when you edit an instance in the [Material Instance Editor](https://dev.epicgames.com/documentation/unreal-engine/unreal-engine-material-instance-editor-ui?application_version=5.8).

If two parameters of the same type have the same name within a Material, they are treated as the same parameter. Changing the value of one parameter in the Material Instance would change the value of both parameter expressions in the Material. You can set a default value for your parameters in the Details Panel. This default value is used in the Material Instance unless it is overridden and modified there.

## Material Expression Properties

All Material Expression nodes contain the same properties that provide different kinds of information. Below, we use a Texture Sample node to highlight these
on properties.

![Material Expression breakdown](https://dev.epicgames.com/community/api/documentation/image/a966d475-7795-4821-b438-a3f555b832d6)

| Number | Property Name | Description |
| --- | --- | --- |
| 1 | Description | All materials expressions have a common **Desc** (Description) property, which is accessible from the Details Panel. Any text entered into this in this property displays in the Material Editor just above the expression in the workspace. It can be used for any purpose, but usually serves as a good way to leave short notes about the purpose or function of the expression. |
| 2 | Title bar | Displays the name and/or pertinent information about the the Material Expression. |
| 3 | Inputs | Links to any values used by the Material Expression. |
| 4 | Outputs | Links that output the results of the Material Expression operation. |
| 5 | Preview | Displays a preview of the values that are output by the Material Expression. This updates automatically when realtime update is enabled and can be manually updated using the Spacebar. |

### Material Expression Types

These reference pages are organized according to the categories in the Material Editor palette.

- [Related Document](en-us/unreal-engine/unreal-engine-material-expressions-reference.md)

## Expression Index

This is a reference list of many, but not all, Material Expressions. All links shown here can also be accessed through the Expression Types pages listed above.
Additionally, you can use **Ctrl+F** to find the expression node you need and follow the link to its description.

[Atmosphere](https://dev.epicgames.com/documentation/unreal-engine/atmosphere-material-expressions-in-unreal-engine?application_version=5.8)

- [AtmosphericFogColor](https://dev.epicgames.com/documentation/unreal-engine/atmosphere-material-expressions-in-unreal-engine?application_version=5.8)

[Color](https://dev.epicgames.com/documentation/unreal-engine/color-material-expressions-in-unreal-engine?application_version=5.8)

- [Desaturation](https://dev.epicgames.com/documentation/unreal-engine/color-material-expressions-in-unreal-engine?application_version=5.8#desaturation)

[Constants](https://dev.epicgames.com/documentation/unreal-engine/constant-material-expressions-in-unreal-engine?application_version=5.8)

- [Constant](https://dev.epicgames.com/documentation/unreal-engine/constant-material-expressions-in-unreal-engine?application_version=5.8)
- [Constant2Vector](https://dev.epicgames.com/documentation/unreal-engine/constant-material-expressions-in-unreal-engine?application_version=5.8)
- [Constant3Vector](https://dev.epicgames.com/documentation/unreal-engine/constant-material-expressions-in-unreal-engine?application_version=5.8)
- [Constant4Vector](https://dev.epicgames.com/documentation/unreal-engine/constant-material-expressions-in-unreal-engine?application_version=5.8)
- [DistanceCullFade](https://dev.epicgames.com/documentation/unreal-engine/constant-material-expressions-in-unreal-engine?application_version=5.8)
- [PerInstanceFadeAmount](https://dev.epicgames.com/documentation/unreal-engine/constant-material-expressions-in-unreal-engine?application_version=5.8)
- [PerInstanceRandom](https://dev.epicgames.com/documentation/unreal-engine/constant-material-expressions-in-unreal-engine?application_version=5.8)
- [Time](https://dev.epicgames.com/documentation/unreal-engine/constant-material-expressions-in-unreal-engine?application_version=5.8)
- [TwoSidedSign](https://dev.epicgames.com/documentation/unreal-engine/constant-material-expressions-in-unreal-engine?application_version=5.8)
- [VertexColor](https://dev.epicgames.com/documentation/unreal-engine/constant-material-expressions-in-unreal-engine?application_version=5.8)

[Coordinates](https://dev.epicgames.com/documentation/unreal-engine/coordinates-material-expressions-in-unreal-engine?application_version=5.8)

- [ActorPositionWS](https://dev.epicgames.com/documentation/unreal-engine/coordinates-material-expressions-in-unreal-engine?application_version=5.8)
- [CameraPositionWS](https://dev.epicgames.com/documentation/unreal-engine/coordinates-material-expressions-in-unreal-engine?application_version=5.8)
- [LightmapUVs](https://dev.epicgames.com/documentation/unreal-engine/coordinates-material-expressions-in-unreal-engine?application_version=5.8)
- [ObjectOrientation](https://dev.epicgames.com/documentation/unreal-engine/coordinates-material-expressions-in-unreal-engine?application_version=5.8)
- [ObjectPositionWS](https://dev.epicgames.com/documentation/unreal-engine/coordinates-material-expressions-in-unreal-engine?application_version=5.8)
- [ObjectRadius](https://dev.epicgames.com/documentation/unreal-engine/coordinates-material-expressions-in-unreal-engine?application_version=5.8)
- [Panner](https://dev.epicgames.com/documentation/unreal-engine/coordinates-material-expressions-in-unreal-engine?application_version=5.8)
- [ParticlePositionWS](https://dev.epicgames.com/documentation/unreal-engine/coordinates-material-expressions-in-unreal-engine?application_version=5.8)
- [PixelNormalWS](https://dev.epicgames.com/documentation/unreal-engine/coordinates-material-expressions-in-unreal-engine?application_version=5.8)
- [Rotator](https://dev.epicgames.com/documentation/unreal-engine/coordinates-material-expressions-in-unreal-engine?application_version=5.8)
- [SceneTexelSize](https://dev.epicgames.com/documentation/unreal-engine/coordinates-material-expressions-in-unreal-engine?application_version=5.8)
- [ScreenPosition](https://dev.epicgames.com/documentation/unreal-engine/coordinates-material-expressions-in-unreal-engine?application_version=5.8)
- [TextureCoordinate](https://dev.epicgames.com/documentation/unreal-engine/coordinates-material-expressions-in-unreal-engine?application_version=5.8)
- [VertexNormalWS](https://dev.epicgames.com/documentation/unreal-engine/coordinates-material-expressions-in-unreal-engine?application_version=5.8)
- [ViewSize](https://dev.epicgames.com/documentation/unreal-engine/coordinates-material-expressions-in-unreal-engine?application_version=5.8)
- [WorldPosition](https://dev.epicgames.com/documentation/unreal-engine/coordinates-material-expressions-in-unreal-engine?application_version=5.8)

[Custom](https://dev.epicgames.com/documentation/unreal-engine/custom-material-expressions-in-unreal-engine?application_version=5.8)

- [Custom](https://dev.epicgames.com/documentation/unreal-engine/custom-material-expressions-in-unreal-engine?application_version=5.8)

[Depth](https://dev.epicgames.com/documentation/unreal-engine/depth-material-expressions-in-unreal-engine?application_version=5.8)

- [DepthFade](https://dev.epicgames.com/documentation/unreal-engine/depth-material-expressions-in-unreal-engine?application_version=5.8)
- [PixelDepth](https://dev.epicgames.com/documentation/unreal-engine/depth-material-expressions-in-unreal-engine?application_version=5.8)
- [SceneDepth](https://dev.epicgames.com/documentation/unreal-engine/depth-material-expressions-in-unreal-engine?application_version=5.8)

[Font](https://dev.epicgames.com/documentation/unreal-engine/font-material-expressions-in-unreal-engine?application_version=5.8)

- [FontSample](https://dev.epicgames.com/documentation/unreal-engine/font-material-expressions-in-unreal-engine?application_version=5.8)
- [FontSampleParameter](https://dev.epicgames.com/documentation/unreal-engine/font-material-expressions-in-unreal-engine?application_version=5.8)

[Functions](https://dev.epicgames.com/documentation/unreal-engine/material-function-expressions-in-unreal-engine?application_version=5.8)

- [FunctionInput](https://dev.epicgames.com/documentation/unreal-engine/material-function-expressions-in-unreal-engine?application_version=5.8)
- [FunctionOutput](https://dev.epicgames.com/documentation/unreal-engine/material-function-expressions-in-unreal-engine?application_version=5.8)
- [MaterialFunctionCall](https://dev.epicgames.com/documentation/unreal-engine/material-function-expressions-in-unreal-engine?application_version=5.8)
- [StaticBool](https://dev.epicgames.com/documentation/unreal-engine/material-function-expressions-in-unreal-engine?application_version=5.8)
- [StaticSwitch](https://dev.epicgames.com/documentation/unreal-engine/material-function-expressions-in-unreal-engine?application_version=5.8)
- [TextureObject](https://dev.epicgames.com/documentation/unreal-engine/material-function-expressions-in-unreal-engine?application_version=5.8)

[MaterialAttributes](https://dev.epicgames.com/documentation/unreal-engine/material-attributes-expressions-in-unreal-engine?application_version=5.8)

- [BreakMaterialAttributes](https://dev.epicgames.com/documentation/unreal-engine/material-attributes-expressions-in-unreal-engine?application_version=5.8)
- [MakeMaterialAttributes](https://dev.epicgames.com/documentation/unreal-engine/material-attributes-expressions-in-unreal-engine?application_version=5.8)

[Math](https://dev.epicgames.com/documentation/unreal-engine/math-material-expressions-in-unreal-engine?application_version=5.8)

- [Abs](https://dev.epicgames.com/documentation/unreal-engine/math-material-expressions-in-unreal-engine?application_version=5.8)
- [Add](https://dev.epicgames.com/documentation/unreal-engine/math-material-expressions-in-unreal-engine?application_version=5.8)
- [AppendVector](https://dev.epicgames.com/documentation/unreal-engine/math-material-expressions-in-unreal-engine?application_version=5.8)
- [Ceil](https://dev.epicgames.com/documentation/unreal-engine/math-material-expressions-in-unreal-engine?application_version=5.8)
- [Clamp](https://dev.epicgames.com/documentation/unreal-engine/math-material-expressions-in-unreal-engine?application_version=5.8)
- [ComponentMask](https://dev.epicgames.com/documentation/unreal-engine/math-material-expressions-in-unreal-engine?application_version=5.8)
- [Cosine](https://dev.epicgames.com/documentation/unreal-engine/math-material-expressions-in-unreal-engine?application_version=5.8)
- [CrossProduct](https://dev.epicgames.com/documentation/unreal-engine/math-material-expressions-in-unreal-engine?application_version=5.8)
- [Divide](https://dev.epicgames.com/documentation/unreal-engine/math-material-expressions-in-unreal-engine?application_version=5.8)
- [DotProduct](https://dev.epicgames.com/documentation/unreal-engine/math-material-expressions-in-unreal-engine?application_version=5.8)
- [Floor](https://dev.epicgames.com/documentation/unreal-engine/math-material-expressions-in-unreal-engine?application_version=5.8)
- [Fmod](https://dev.epicgames.com/documentation/unreal-engine/math-material-expressions-in-unreal-engine?application_version=5.8)
- [Frac](https://dev.epicgames.com/documentation/unreal-engine/math-material-expressions-in-unreal-engine?application_version=5.8)
- [If](https://dev.epicgames.com/documentation/unreal-engine/math-material-expressions-in-unreal-engine?application_version=5.8)
- [LinearInterpolate](https://dev.epicgames.com/documentation/unreal-engine/math-material-expressions-in-unreal-engine?application_version=5.8)
- [Multiply](https://dev.epicgames.com/documentation/unreal-engine/math-material-expressions-in-unreal-engine?application_version=5.8)
- [Normalize](https://dev.epicgames.com/documentation/unreal-engine/math-material-expressions-in-unreal-engine?application_version=5.8)
- [OneMinus](https://dev.epicgames.com/documentation/unreal-engine/math-material-expressions-in-unreal-engine?application_version=5.8)
- [Power](https://dev.epicgames.com/documentation/unreal-engine/math-material-expressions-in-unreal-engine?application_version=5.8)
- [Sine](https://dev.epicgames.com/documentation/unreal-engine/math-material-expressions-in-unreal-engine?application_version=5.8)
- [SquareRoot](https://dev.epicgames.com/documentation/unreal-engine/math-material-expressions-in-unreal-engine?application_version=5.8)
- [Subtract](https://dev.epicgames.com/documentation/unreal-engine/math-material-expressions-in-unreal-engine?application_version=5.8)

[**[Parameters](https://dev.epicgames.com/documentation/unreal-engine/material-parameter-expressions-in-unreal-engine?application_version=5.8)**](designing-visuals-rendering-and-graphics/materials/material-expressions/parameters)

- [CollectionParameters](https://dev.epicgames.com/documentation/unreal-engine/material-parameter-expressions-in-unreal-engine?application_version=5.8#collection-parameters)
- [DynamicParameter](https://dev.epicgames.com/documentation/unreal-engine/material-parameter-expressions-in-unreal-engine?application_version=5.8#dynamic-parameter)
- [FontSampleParameter](https://dev.epicgames.com/documentation/unreal-engine/material-parameter-expressions-in-unreal-engine?application_version=5.8#font-sample-parameter)
- [ScalarParameter](https://dev.epicgames.com/documentation/unreal-engine/material-parameter-expressions-in-unreal-engine?application_version=5.8#scalar-parameter)
- [StaticBoolParameter](https://dev.epicgames.com/documentation/unreal-engine/material-parameter-expressions-in-unreal-engine?application_version=5.8#static-bool-parameter)
- [StaticSwitchParameter](https://dev.epicgames.com/documentation/unreal-engine/material-parameter-expressions-in-unreal-engine?application_version=5.8#static-switch-parameter)
- [StaticComponentMaskParameter](https://dev.epicgames.com/documentation/unreal-engine/material-parameter-expressions-in-unreal-engine?application_version=5.8#static-component-mask-parameter)
- [VectorParameter](https://dev.epicgames.com/documentation/unreal-engine/material-parameter-expressions-in-unreal-engine?application_version=5.8#vector-parameter)
- [TextureObjectParameter](https://dev.epicgames.com/documentation/unreal-engine/material-parameter-expressions-in-unreal-engine?application_version=5.8#texture-object-parameter)
- [TextureSampleParameter2D](https://dev.epicgames.com/documentation/unreal-engine/material-parameter-expressions-in-unreal-engine?application_version=5.8#texture-sample-parameter2-d)
- [TextureSampleParameterSubUV](https://dev.epicgames.com/documentation/unreal-engine/material-parameter-expressions-in-unreal-engine?application_version=5.8#texture-sample-parameter-sub-uv)
- [TextureSampleParameterCube](https://dev.epicgames.com/documentation/unreal-engine/material-parameter-expressions-in-unreal-engine?application_version=5.8#texture-sample-parameter-cube)
- [TextureSampleParameterMovie](https://dev.epicgames.com/documentation/unreal-engine/material-parameter-expressions-in-unreal-engine?application_version=5.8#texture-sample-parameter-movie)

[Particles](https://dev.epicgames.com/documentation/unreal-engine/particle-material-expressions-in-unreal-engine?application_version=5.8)

- [DynamicParameter](https://dev.epicgames.com/documentation/unreal-engine/particle-material-expressions-in-unreal-engine?application_version=5.8)
- [ParticleColor](https://dev.epicgames.com/documentation/unreal-engine/particle-material-expressions-in-unreal-engine?application_version=5.8)
- [ParticleDirection](https://dev.epicgames.com/documentation/unreal-engine/particle-material-expressions-in-unreal-engine?application_version=5.8)
- [ParticleMacroUV](https://dev.epicgames.com/documentation/unreal-engine/particle-material-expressions-in-unreal-engine?application_version=5.8)
- [ParticleMotionBlurFade](https://dev.epicgames.com/documentation/unreal-engine/particle-material-expressions-in-unreal-engine?application_version=5.8)
- [ParticlePositionWS](https://dev.epicgames.com/documentation/unreal-engine/particle-material-expressions-in-unreal-engine?application_version=5.8)
- [ParticleRadius](https://dev.epicgames.com/documentation/unreal-engine/particle-material-expressions-in-unreal-engine?application_version=5.8)
- [ParticleRelativeTime](https://dev.epicgames.com/documentation/unreal-engine/particle-material-expressions-in-unreal-engine?application_version=5.8)
- [ParticleSize](https://dev.epicgames.com/documentation/unreal-engine/particle-material-expressions-in-unreal-engine?application_version=5.8)
- [ParticleSpeed](https://dev.epicgames.com/documentation/unreal-engine/particle-material-expressions-in-unreal-engine?application_version=5.8)
- [SphericalParticleOpacity](https://dev.epicgames.com/documentation/unreal-engine/particle-material-expressions-in-unreal-engine?application_version=5.8)
- [ParticleSubUV](https://dev.epicgames.com/documentation/unreal-engine/particle-material-expressions-in-unreal-engine?application_version=5.8)
- [TextureSampleParameterSubUV](https://dev.epicgames.com/documentation/unreal-engine/particle-material-expressions-in-unreal-engine?application_version=5.8)

[**[Terrain](https://dev.epicgames.com/documentation/unreal-engine/landscape-material-expressions-in-unreal-engine?application_version=5.8)**](designing-visuals-rendering-and-graphics/materials/material-expressions/landscape)

- [LandscapeLayerBlend](https://dev.epicgames.com/documentation/unreal-engine/landscape-material-expressions-in-unreal-engine?application_version=5.8#landscape-layer-blend)
- [LandscapeLayerCoords](https://dev.epicgames.com/documentation/unreal-engine/landscape-material-expressions-in-unreal-engine?application_version=5.8#landscape-layer-coords)
- [LandscapeLayerSwitch](https://dev.epicgames.com/documentation/unreal-engine/landscape-material-expressions-in-unreal-engine?application_version=5.8#landscape-layer-switch)

[Texture](https://dev.epicgames.com/documentation/unreal-engine/texture-material-expressions-in-unreal-engine?application_version=5.8)

- [FontSample](https://dev.epicgames.com/documentation/unreal-engine/texture-material-expressions-in-unreal-engine?application_version=5.8)
- [FontSampleParameter](https://dev.epicgames.com/documentation/unreal-engine/texture-material-expressions-in-unreal-engine?application_version=5.8)
- [SceneColor](https://dev.epicgames.com/documentation/unreal-engine/texture-material-expressions-in-unreal-engine?application_version=5.8)
- [TextureObject](https://dev.epicgames.com/documentation/unreal-engine/texture-material-expressions-in-unreal-engine?application_version=5.8)
- [TextureSample](https://dev.epicgames.com/documentation/unreal-engine/texture-material-expressions-in-unreal-engine?application_version=5.8)

[**[Utility](https://dev.epicgames.com/documentation/unreal-engine/utility-material-expressions-in-unreal-engine?application_version=5.8)**](designing-visuals-rendering-and-graphics/materials/material-expressions/utility)

- [AntialiasedTextureMask](https://dev.epicgames.com/documentation/unreal-engine/utility-material-expressions-in-unreal-engine?application_version=5.8#antialiased-texture-mask)
- [BlackBody](https://dev.epicgames.com/documentation/unreal-engine/utility-material-expressions-in-unreal-engine?application_version=5.8#black-body)
- [BumpOffset](https://dev.epicgames.com/documentation/unreal-engine/utility-material-expressions-in-unreal-engine?application_version=5.8#bump-offset)
- [ConstantBiasScale](https://dev.epicgames.com/documentation/unreal-engine/utility-material-expressions-in-unreal-engine?application_version=5.8#constant-bias-scale)
- [DDX](https://dev.epicgames.com/documentation/unreal-engine/utility-material-expressions-in-unreal-engine?application_version=5.8#ddx)
- [DDY](https://dev.epicgames.com/documentation/unreal-engine/utility-material-expressions-in-unreal-engine?application_version=5.8#ddy)
- [DepthFade](https://dev.epicgames.com/documentation/unreal-engine/utility-material-expressions-in-unreal-engine?application_version=5.8#depth-fade)
- [DepthOfFieldFunction](https://dev.epicgames.com/documentation/unreal-engine/utility-material-expressions-in-unreal-engine?application_version=5.8#depth-of-field-function)
- [Desaturation](https://dev.epicgames.com/documentation/unreal-engine/utility-material-expressions-in-unreal-engine?application_version=5.8#desaturation)
- [Distance](https://dev.epicgames.com/documentation/unreal-engine/utility-material-expressions-in-unreal-engine?application_version=5.8#distance)
- [DistanceFieldGradient](https://dev.epicgames.com/documentation/unreal-engine/utility-material-expressions-in-unreal-engine?application_version=5.8#distance-field-gradient)
- [DistanceToNearestSurface](https://dev.epicgames.com/documentation/unreal-engine/utility-material-expressions-in-unreal-engine?application_version=5.8#distance-to-nearest-surface)
- [FeatureLevelSwitch](https://dev.epicgames.com/documentation/unreal-engine/utility-material-expressions-in-unreal-engine?application_version=5.8#feature-level-switch)
- [Fresnel](https://dev.epicgames.com/documentation/unreal-engine/utility-material-expressions-in-unreal-engine?application_version=5.8#fresnel)
- [LightmassReplace](https://dev.epicgames.com/documentation/unreal-engine/utility-material-expressions-in-unreal-engine?application_version=5.8#lightmass-replace)
- [LinearInterpolate](https://dev.epicgames.com/documentation/unreal-engine/utility-material-expressions-in-unreal-engine?application_version=5.8#linear-interpolate)
- [Noise](https://dev.epicgames.com/documentation/unreal-engine/utility-material-expressions-in-unreal-engine?application_version=5.8#noise)
- [Previous Frame Switch](https://dev.epicgames.com/documentation/unreal-engine/utility-material-expressions-in-unreal-engine?application_version=5.8#previous-frame-switch)
- [QualitySwitch](https://dev.epicgames.com/documentation/unreal-engine/utility-material-expressions-in-unreal-engine?application_version=5.8#quality-switch)
- [RotateAboutAxis](https://dev.epicgames.com/documentation/unreal-engine/utility-material-expressions-in-unreal-engine?application_version=5.8#distance)
- [SphereMask](https://dev.epicgames.com/documentation/unreal-engine/utility-material-expressions-in-unreal-engine?application_version=5.8#sphere-mask)
- Thin Translucent
- [Vector Noise](https://dev.epicgames.com/documentation/unreal-engine/utility-material-expressions-in-unreal-engine?application_version=5.8#vector-noise)

[VectorOps](https://dev.epicgames.com/documentation/unreal-engine/vector-operation-material-expressions-in-unreal-engine?application_version=5.8)

- [AppendVector](https://dev.epicgames.com/documentation/unreal-engine/vector-operation-material-expressions-in-unreal-engine?application_version=5.8)
- [ComponentMask](https://dev.epicgames.com/documentation/unreal-engine/vector-operation-material-expressions-in-unreal-engine?application_version=5.8)
- [CrossProduct](https://dev.epicgames.com/documentation/unreal-engine/vector-operation-material-expressions-in-unreal-engine?application_version=5.8)
- [DeriveNormalZ](https://dev.epicgames.com/documentation/unreal-engine/vector-operation-material-expressions-in-unreal-engine?application_version=5.8)
- [DotProduct](https://dev.epicgames.com/documentation/unreal-engine/vector-operation-material-expressions-in-unreal-engine?application_version=5.8)
- [Normalize](https://dev.epicgames.com/documentation/unreal-engine/vector-operation-material-expressions-in-unreal-engine?application_version=5.8)
- [Transform](https://dev.epicgames.com/documentation/unreal-engine/vector-operation-material-expressions-in-unreal-engine?application_version=5.8)
- [TransformPosition](https://dev.epicgames.com/documentation/unreal-engine/vector-operation-material-expressions-in-unreal-engine?application_version=5.8)

[Vectors](https://dev.epicgames.com/documentation/unreal-engine/vector-material-expressions-in-unreal-engine?application_version=5.8)

- [ActorPositionWS](https://dev.epicgames.com/documentation/unreal-engine/vector-material-expressions-in-unreal-engine?application_version=5.8)
- [CameraPositionWS](https://dev.epicgames.com/documentation/unreal-engine/vector-material-expressions-in-unreal-engine?application_version=5.8)
- [CameraVectorWS](https://dev.epicgames.com/documentation/unreal-engine/vector-material-expressions-in-unreal-engine?application_version=5.8)
- [Constant2Vector](https://dev.epicgames.com/documentation/unreal-engine/vector-material-expressions-in-unreal-engine?application_version=5.8)
- [Constant3Vector](https://dev.epicgames.com/documentation/unreal-engine/vector-material-expressions-in-unreal-engine?application_version=5.8)
- [Constant4Vector](https://dev.epicgames.com/documentation/unreal-engine/vector-material-expressions-in-unreal-engine?application_version=5.8)
- [LightVector](https://dev.epicgames.com/documentation/unreal-engine/vector-material-expressions-in-unreal-engine?application_version=5.8)
- [ObjectBounds](https://dev.epicgames.com/documentation/unreal-engine/vector-material-expressions-in-unreal-engine?application_version=5.8)
- [ObjectOrientation](https://dev.epicgames.com/documentation/unreal-engine/vector-material-expressions-in-unreal-engine?application_version=5.8)
- [ObjectPositionWS](https://dev.epicgames.com/documentation/unreal-engine/vector-material-expressions-in-unreal-engine?application_version=5.8)
- [ParticlePositionWS](https://dev.epicgames.com/documentation/unreal-engine/vector-material-expressions-in-unreal-engine?application_version=5.8)
- [PixelNormalWS](https://dev.epicgames.com/documentation/unreal-engine/vector-material-expressions-in-unreal-engine?application_version=5.8)
- [ReflectionVectorWS](https://dev.epicgames.com/documentation/unreal-engine/vector-material-expressions-in-unreal-engine?application_version=5.8)
- [VertexNormalWS](https://dev.epicgames.com/documentation/unreal-engine/vector-material-expressions-in-unreal-engine?application_version=5.8)
