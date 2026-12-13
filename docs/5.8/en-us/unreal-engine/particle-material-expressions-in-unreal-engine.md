# Particle Material Expressions

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/particle-material-expressions-in-unreal-engine

> Application Version: 5.8

Expressions used for creating Materials for emitters in Particle Systems.

## DynamicParameter

The **DynamicParameter** expression provides a conduit for particle emitters to pass up to four values to the Material to be used in any manner. These values are set in **Cascade** by means of a **ParameterDynamic** module placed on an emitter.

| Property | Description |
| --- | --- |
| **Param Names** | An array of the names of the parameters. The values here will determine the text displayed on the outputs of the expression in the Material Editor and will be the names used to reference the parameters in the ParameterDynamic module in Cascade. |
| **Default Value** | Specifies the initial values that the parameter outputs (Vector4). |
| Outputs |  |
| **Param1** | Outputs the value of the first parameter in the Param names property. The name of this output can change based on the values in the Param Names property. |
| **Param2** | Outputs the value of the second parameter in the Param names property. The name of this output can change based on the values in the Param Names property. |
| **Param3** | Outputs the value of the third parameter in the Param names property. The name of this output can change based on the values in the Param Names property. |
| **Param4** | Outputs the value of the fourth parameter in the Param names property. The name of this output can change based on the values in the Param Names property. |

## ParticleColor

The **ParticleColor** expression ties into the current color of a given particle based on any per-particle color data defined within **Cascade**. This must be plugged into the appropriate channel (Emissive Color).

| Item | Description |
| --- | --- |
| Outputs |  |
| **RGB** | Outputs the combined RGB vector data. |
| **R** | Outputs the red channel data. |
| **G** | Outputs the green channel data. |
| **B** | Outputs the blue channel data. |
| **A** | Outputs the alpha channel data. |

![Particle Color Example](https://d1iv7db44yhgxn.cloudfront.net/documentation/images/f58e3260-4383-45f0-a0cc-19af9ee7a53e/particle-color.png)

In this example, you can see where the ParticleColor expression is providing color to the particles as defined within the particle system.

## ParticleDirection

The **ParticleDirection** expression outputs Vector3 (RGB) data on a per-particle basis, representing the direction a given particle is currently traveling.

![Particle Direction Example](https://d1iv7db44yhgxn.cloudfront.net/documentation/images/1dbc40fd-8262-45f6-9a05-8387bc1fc057/particle-direction.png)

You can see in the comparison below how the color of the particles is changing based on the current direction each particle is traveling.

![Fountain vertical](https://d1iv7db44yhgxn.cloudfront.net/documentation/images/cf846c02-710e-4fcd-9d29-c8ce1ff4865e/fountain-01.png)
![Fountain with turbulence](https://d1iv7db44yhgxn.cloudfront.net/documentation/images/cfaee3e6-4f8d-41c5-bd1a-4d176c3616a8/fountain-02.png)

**Note how the color changes as the particles change directions.**

## ParticleMacroUV

The **ParticleMacroUV** expression outputs UV texture coordinates that can be used to map any 2d texture onto the entire particle system in a continuous way, meaning the texture will be seamless across particles. The UVs will be centered around MacroUVPosition (specified in Cascade on the ParticleSystem, under the MacroUV category) and MacroUVRadius determines the world space radius that the UVs should tile at. The ParticleMacroUV node is useful for mapping continuous noise onto particles to break up the pattern introduced by mapping a texture onto each particle with normal texture coordinates.

| Item | Description |
| --- | --- |
| Properties |  |
| **Use View Space** | If true, effectively offsets the coordinates based on the depth of each sprite and creates a parallax effect, which can be useful for giving explosions a radial blur look |

![Particle Macro UV Example](https://d1iv7db44yhgxn.cloudfront.net/documentation/images/b6a74270-3be4-4edc-852b-240d1172dae1/particle-macro-uv.png)

## ParticleMotionBlurFade

The **ParticleMotionBlurFade** expression outputs a value representing the amount of fade on a particle as a result of motion blur. A value of 1 represents no blur, black represents complete blur.

![Particle Motion Blur Fade](https://d1iv7db44yhgxn.cloudfront.net/documentation/images/a035e295-46e9-4985-a3da-d06ac3f9535f/particle-motion-blur-fade.png)

## ParticlePositionWS

The **ParticlePositionWS** expression outputs Vector3 (RGB) data representing each individual particle's position in world space.

![Particle Position WS example](https://d1iv7db44yhgxn.cloudfront.net/documentation/images/f95e3f5e-95d9-481a-8cb5-5d61fd1c7387/particle-position-worldspace.png)

In this image, ParticlePositionWS is being fed into emissive color to visualize the data. The particle system has been scaled up to show how the color is changing based on position.

## ParticleRadius

The **ParticleRadius** expression outputs the radius in Unreal units of each particle individually. This allows, for example, for changes to be made to a material once the radius has reached a certain point.

![Particle Radius Example](https://d1iv7db44yhgxn.cloudfront.net/documentation/images/d90aa257-76fa-42ee-8d2c-fe5f1ee9acd5/particle-radius.png)

In this image, the particles are shifting from green to red as their radius exceeds 7 units.

## ParticleRelativeTime

The **ParticleRelativeTime** expression outputs a number between 0 and 1 representing a particle's age, with 0 being the moment of birth and 1 being the moment of death.

![Particle Relative Time Example](https://d1iv7db44yhgxn.cloudfront.net/documentation/images/20926701-3b4b-4531-8af1-bd9ab38a9e90/particle-relative-time.png)

In this example, you can see the particle relative time fed into the emissive color, resulting in particles that are fading from black at the moment of birth to white as they approach death.

## ParticleSize

The **Particle Size** expression outputs the X and Y size of a particle sprite. This can then be used to drive some aspect of a Material.

![Particle Size Example](https://d1iv7db44yhgxn.cloudfront.net/documentation/images/0f61f9d8-db86-4c3f-9ed5-b02d0d228869/particlesize.png)
![Particle Size graph](https://d1iv7db44yhgxn.cloudfront.net/documentation/images/455ac57f-1ed9-48f7-8545-5bc61642b9ff/particle-size.png)

*Click image for full view.*

In the example above, Particle Size is being multiplied into Particle Color. Notice that we are masking the output so that we only use the Green channel, which corresponds to the Y-Axis, or the length of the particles. This means that as the particles stretch out, they become brighter in color. As they shrink, they will become dimmer.

## ParticleSpeed

**ParticleSpeed** outputs the current speed each particle is traveling, measured in Unreal units per second.

![Particle Speed Graph](https://d1iv7db44yhgxn.cloudfront.net/documentation/images/1794ccc6-9362-4c2f-bef3-9f8ae2167e42/particle-speed-graph.png)

In this example, particle speed is feeding the color of the particles, which is then divided by 10 provide more meaningful results. The particles become black as they slow down.

## SphericalParticleOpacity

The **SphericalParticleOpacity** expression creates a procedural opacity map to cause sprite particles to appear spherical. This can be much simpler than having to create an import a texture map for a similar effect.

| Item | Description |
| --- | --- |
| Inputs |  |
| **Density** | This 0-1 value controls the density of the sphere map. Lower values result in more transparent spheres. Default is 1. |

![Before](https://d1iv7db44yhgxn.cloudfront.net/documentation/images/0dd2fa76-8e6c-4a4b-b187-cc0c123a2dda/spo_before.png)

![After](https://d1iv7db44yhgxn.cloudfront.net/documentation/images/d614032e-1008-4120-beb9-a8fc4185d303/spo_after.png)

![Particle Spherical Opacity graph](https://d1iv7db44yhgxn.cloudfront.net/documentation/images/2d5fac72-39e8-4b16-9e96-fa897a8a1176/spherical-particle-opacity.png)

## ParticleSubUV

The **ParticleSubUV** expression is used to render sub-images of a texture to a particle. ParticleSubUV is similar to a flipbook, except that ParticleSubUV allows the texture animation to be manipulated in Cascade.

| Item | Description |
| --- | --- |
| Properties |  |
| **Blend** | Blends together each frame of the SubUV sprite layout, rather than instantly "popping" from one frame to the next. |
| **Texture** | Specifies the texture to use. |
| **Sampler Type** | The type of data that will be sampled and output from the node. |
| **MipValueMode** | Selects how to customize the sample's mip-level or derivatives from the default hardware computed. Affects the look and performance. |
| Inputs |  |
| **UVs** | The UV input is ignored and does nothing. |
| Outputs |  |
| **RGB** | Outputs the three-channel RGB vector value of the color. |
| **R** | Outputs the red channel of the color. |
| **G** | Outputs the green channel of the color. |
| **B** | Outputs the blue channel of the color. |
| **A** | Outputs the alpha channel of the color. If a texture does not contain an alpha channel, connecting the 'alpha' channel to something, while not technically illegal, will always result in zero (black). |

![Particle Sub UV Example](https://d1iv7db44yhgxn.cloudfront.net/documentation/images/31ec81ef-fcfe-43dc-995a-1420e7182360/particle-sub-uv.png)

## TextureSampleParameterSubUV

The **TextureSampleParameterSubUV** expression is identical to the [ParticleSubUV](particle-material-expressions-in-unreal-engine.md#particlesubuv) except that it is a parameter that can be modified in instances of the material and through code.

| Item | Description |
| --- | --- |
| Properties |  |
| **Parameter Name** | Specifies the name used to identify the parameter in instances of the Material and through code. |
| **Group** | Provides a way to organize parameter names into groups, or categories, within a MaterialInstanceConstant. All parameters within a Material that have the same Group property name will be listed underneath that category in the Instance Editor. |
| **Blend** | Blends together each frame of the SubUV sprite layout, rather than instantly "popping" from one frame to the next. |
| **Texture** | Specifies the texture sampled by the expression. |
| **Sampler Type** | The type of data that will be sampled and output from the node. |
| **MipValueMode** | Selects how to customize the sample's mip-level or derivatives from the default hardware computed. Affects the look and performance. |
| Inputs |  |
| **UVs** | The UV input is ignored and does nothing. |
| Outputs |  |
| **RGB** | Outputs the three-channel RGB vector value of the color. |
| **R** | Outputs the red channel of the color. |
| **G** | Outputs the green channel of the color. |
| **B** | Outputs the blue channel of the color. |
| **A** | Outputs the alpha channel of the color. If a texture does not contain an alpha channel, connecting the 'alpha' channel to something, while not technically illegal, will always result in zero (black). |
