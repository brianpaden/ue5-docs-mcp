# Physically Based Materials

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/physically-based-materials-in-unreal-engine

> Application Version: 5.8

An overview of the primary physically based Material inputs and how best to use them.

![Image](https://dev.epicgames.com/community/api/documentation/image/10bb90ba-9ace-4c5b-84d2-0eefc634e024)

This document is designed to provide guidelines and best practices for working within Unreal Engine's **physically based Materials** system. It assumes that you have some familiarity with the Material creation process in Unreal Engine. If you are completely new to Materials in Unreal Engine, you may prefer to start with the [Essential Material Concepts](designing-visuals-rendering-and-graphics/materials/essential-concepts) page.

This page focuses only on the Material attributes that are directly related to the physically based shading workflow. For a complete breakdown of all inputs on the Main Material node, see the [Material Inputs](material-inputs-in-unreal-engine.md) page.

## What Does Physically Based Mean?

**Physically based rendering** (PBR) means that surfaces approximate the way light behaves in the real world, as opposed to the way we intuitively think it should. Materials that adhere to PBR principles are more accurate and typically more natural looking than a shading workflow that relies fully on artist intuition to set parameters.

Physically based Materials work equally well in all lighting environments. In addition, Material values can be less complex and interdependent, resulting in a more user-friendly Material creation workflow. These benefits are applicable even for non-photorealistic rendering, as evident in films from Pixar [[4]](physically-based-materials-in-unreal-engine.md) and Disney [[3]](physically-based-materials-in-unreal-engine.md).

> [!NOTE]
> For an in depth technical look at Unreal Engine's physically based Material and shading model, refer to this SIGGRAPH presentation [2](physically-based-materials-in-unreal-engine.md).

## PBR Material Attributes

These are the Material attributes that are directly related to the physically based aspect of Unreal Materials.

- [Base Color](physically-based-materials-in-unreal-engine.md#base-color)
- [Roughness](physically-based-materials-in-unreal-engine.md#roughness)
- [Metallic](physically-based-materials-in-unreal-engine.md#metallic)
- [Specular](physically-based-materials-in-unreal-engine.md#specular)

> [!NOTE]
> All of these inputs are designed to accept values between 0 and 1. In the case of Base Color this means a color or texture sample with RGB values that fall between 0 and 1.

Physically based values can be measured from real world Materials. Some examples are given below.

### Base Color

Base Color defines the overall color of the Material. The Base Color input accepts a **Vector3 (RGB)** value where each channel is automatically clamped between 0 and 1.

![Base Color](https://dev.epicgames.com/community/api/documentation/image/86266568-04a5-434d-a68b-d46f68aa1e74)

If taken from the real world, this is the color when photographed using a polarizing filter (polarization removes the specular of nonmetals when aligned).

**Measured BaseColor values for nonmetals (intensity only):**

| Material | BaseColor Intensity |
| --- | --- |
| Charcoal | 0.02 |
| Fresh asphalt | 0.02 |
| Worn asphalt | 0.08 |
| Bare soil | 0.13 |
| Green grass | 0.21 |
| Desert sand | 0.36 |
| Fresh concrete | 0.51 |
| Ocean Ice | 0.56 |
| Fresh snow | 0.81 |

**Measured BaseColors for metals:**

| Material | BaseColor (R, G, B) |
| --- | --- |
| Iron | (0.560, 0.570, 0.580) |
| Silver | (0.972, 0.960, 0.915) |
| Aluminum | (0.913, 0.921, 0.925) |
| Gold | (1.000, 0.766, 0.336) |
| Copper | (0.955, 0.637, 0.538) |
| Chromium | (0.550, 0.556, 0.554) |
| Nickel | (0.660, 0.609, 0.526) |
| Titanium | (0.542, 0.497, 0.449) |
| Cobalt | (0.662, 0.655, 0.634) |
| Platinum | (0.672, 0.637, 0.585) |

### Roughness

The Roughness input controls how rough or smooth a Material's surface is. In the Material this manifests as how sharp or blurry reflections appear on the Material.

Rough Materials scatter reflected light in more directions than smooth Materials, which results in diffuse, sometimes subtle reflections. Smooth surfaces reflect light more uniformly, resulting in clear, focused reflections or specular highlights.

- A Roughness of 0 (smooth) results in a mirror reflection.
- A Roughness of 1 (rough) results in a diffuse or matte surface.

*Roughness values from 0 to 1. Nonmetal top, metal bottom.*

_Roughness values from 0 to 1._

1. ![Step 1](https://dev.epicgames.com/community/api/documentation/image/6dffe6c6-f77a-47c6-b644-10cda1827c08)
2. ![Step 2](https://dev.epicgames.com/community/api/documentation/image/af382db0-9377-4065-bfeb-4fe17d602337)
3. ![Step 3](https://dev.epicgames.com/community/api/documentation/image/ab80f983-c156-482c-b347-19fc718d0b26)
4. ![Step 4](https://dev.epicgames.com/community/api/documentation/image/dc72716d-9b41-4a86-90ff-59d4a28271fa)
5. ![Step 5](https://dev.epicgames.com/community/api/documentation/image/2dde6c28-6bad-443f-ab0e-d45ef3d772f1)
6. ![Step 6](https://dev.epicgames.com/community/api/documentation/image/ba9f641a-3e44-43b5-be1e-26bbbb02ba71)
7. ![Step 7](https://dev.epicgames.com/community/api/documentation/image/0dc4f2a9-6223-4cea-833d-eca528f188e0)
8. ![Step 8](https://dev.epicgames.com/community/api/documentation/image/111000fa-a2b1-421d-9253-1ec72dae4e1d)
9. ![Step 9](https://dev.epicgames.com/community/api/documentation/image/7b4be3c5-c90e-4e01-82aa-0a2d7edcc0a8)
10. ![Step 10](https://dev.epicgames.com/community/api/documentation/image/4ed53b6f-6f57-4837-9441-502ee7b1a393)
11. ![Step 11](https://dev.epicgames.com/community/api/documentation/image/8a60ff2e-f7ab-45ab-9931-13c956a744f4)
12. ![Step 12](https://dev.epicgames.com/community/api/documentation/image/393fff0c-4911-445e-abc8-6c719099137f)
13. ![Step 13](https://dev.epicgames.com/community/api/documentation/image/6d1d2e35-49f0-454d-9827-86a8b23a3fa4)
14. ![Step 14](https://dev.epicgames.com/community/api/documentation/image/334203e2-e328-44bf-8e42-25401056ff1f)
15. ![Step 15](https://dev.epicgames.com/community/api/documentation/image/fa9b241b-7f93-4e1f-8cc4-14ee11f0a3f3)
16. ![Step 16](https://dev.epicgames.com/community/api/documentation/image/6f41e644-f4b8-4d41-bd63-dafd6d002727)
17. ![Step 17](https://dev.epicgames.com/community/api/documentation/image/9ac3fc65-868e-49bf-a12f-1d54ad2e1dff)
18. ![Step 18](https://dev.epicgames.com/community/api/documentation/image/8792bf06-16db-48e1-a992-b4901941d900)
19. ![Step 19](https://dev.epicgames.com/community/api/documentation/image/7210cd92-d3a3-4576-bacb-366eb7c73e30)
20. ![Step 20](https://dev.epicgames.com/community/api/documentation/image/ebaf03c4-ff7f-49bc-a90d-ac125c90cc22)
21. ![Step 21](https://dev.epicgames.com/community/api/documentation/image/f2a56b35-e566-4aab-a622-16094b850040)

#### Mapping Roughness

Roughness is frequently mapped on objects using a grayscale texture to add physical variation to a surface. Dark areas on a roughness map appear mirrorlike on the Material, while light areas are rough and appear less reflective.

The video below shows the Roughness value increasing from 0 to 1, with a perlin texture controlling the distribution of **light (rough)** and **dark (smooth)** values. At 0, the Material preview is completely mirrorlike. At 1, the Material is perfectly matte. In-between values are more interesting, as parts of the surface appear smooth and parts appear rough.

[Video: 1_4goroask](https://dev.epicgames.com/community/api/cms/videos/1_4goroask/embed.html)

Roughness maps are frequently used to add scruffs, smudges, or other imperfections to Materials like plastic and metal.

#### Roughness vs. Specular

The interplay between roughness and specular is an important point to understand, particularly if you were working in Unreal Engine before the PBR workflow was adopted.

**Specularity** refers to the amount of [specular light](https://en.wikipedia.org/wiki/Specular_reflection) reflected by a surface. This value is inherent to the Material type, and usually the default value of 0.5 is accurate. The Specular input is **not used for reflection/specularity maps** or to add surface variation. These should be handled in the Roughness map.

### Metallic

The Metallic input accepts a value between 0 and 1, and defines whether your Material behaves as a metal or nonmetal.

In most cases, you should treat Metallic as a binary property in Unreal Engine. For pure surfaces, such as pure metal, pure stone, pure plastic, and so on, you should set Metallic to **either 0 or 1**, not anything in between. When creating hybrid surfaces like corroded, dusty, or rusty metals, you may find that you need some value between 0 and 1.

- **Nonmetals** have a Metallic value of 0. This is the default value.
- **Metals** have a Metallic value of 1.

![Metallic values](https://dev.epicgames.com/community/api/documentation/image/0bcb0dbf-a86f-47a5-994d-af27b67e05c9)

*Metallic values 0 to 1.*

> [!TIP]
> You may be reluctant at first to make any Material completely metallic. Resist the impulse to use partial values unless you have a good reason.

This example shows how a surface changes when Metallic is increased from 0 to 1 on a Material with relatively low Roughness.

_Metallic values from 0 to 1._

1. ![Step 1](https://dev.epicgames.com/community/api/documentation/image/7ab3950e-c132-4ae3-aaa0-ab635b10a85c)
2. ![Step 2](https://dev.epicgames.com/community/api/documentation/image/df0c7c6a-6c1a-4313-a94a-13a8b8f769e4)
3. ![Step 3](https://dev.epicgames.com/community/api/documentation/image/b91e1121-2413-4271-accc-f290e6c71245)
4. ![Step 4](https://dev.epicgames.com/community/api/documentation/image/c65f307b-6e2d-4b78-bbb5-6e8889acef0f)
5. ![Step 5](https://dev.epicgames.com/community/api/documentation/image/3da145a8-d69a-419b-a4fe-8f4b34754025)
6. ![Step 6](https://dev.epicgames.com/community/api/documentation/image/f9487e45-0281-4bd5-be06-ee13a3e4671f)
7. ![Step 7](https://dev.epicgames.com/community/api/documentation/image/9ef493a1-455f-41fa-9e53-95185ad751eb)
8. ![Step 8](https://dev.epicgames.com/community/api/documentation/image/c7775933-d7a5-4adb-be5a-3eabb0f468e7)
9. ![Step 9](https://dev.epicgames.com/community/api/documentation/image/c2bb7901-c8c9-479e-aa04-e443afeb98e6)
10. ![Step 10](https://dev.epicgames.com/community/api/documentation/image/516e2aa6-1dc4-4341-8445-1fe7a416c017)
11. ![Step 11](https://dev.epicgames.com/community/api/documentation/image/503452d1-cd4d-4175-a466-b6515449911b)

#### Mapping Metallic

Metals and nonmetals are often present in the same Material. Consider a metal panel, with a coat of paint covering some or all of the metal.

Paint is a nonmetal, so the Metallic value should be 0 in any regions covered by paint. Anywhere the metal panel is visible, the Metalic value should be 1.

This should be handled with a black and white mask passed into the Metallic input. Paint does not blend with metal, it sits on top of it. Your Metallic map should not contain intermediate grayscale values, only black and white. You could also use Material Layers to achieve similar results.

### Specular

The Specular input takes a value between 0 and 1, and controls how much specular light the surface reflects.

- A Specular value of 0 is fully non-reflective.
- A Specular value of 1 is fully reflective.

Unreal Engine uses a **default Specular of 0.5**, which represents approximately 4% specular reflection. This value is accurate for a vast majority of materials.

> [!TIP]
> For very diffuse Materials, you may be inclined to set this to zero. Resist! All Materials have specular, see this post for examples [[5]](physically-based-materials-in-unreal-engine.md).. The correct way to make very diffuse Materials is to use a high Roughness value.

### Cavity Maps

One reason to modify Specular is to add micro occlusion or small scale shadowing, say from cracks represented in the normal map. These are sometimes referred to as cavities.
Small scale geometry, especially details only present in the high poly and baked into the normal map, will not be picked up by the renderer's real-time shadows.

To capture this shadowing, you can generate a cavity map, which is typically an AO map with very short trace distance. This is multiplied by the final BaseColor before output and multiplied with 0.5 (Specular default) as the Specular output.

To be clear this is BaseColor = Cavity*OldBaseColor, Specular = Cavity*0.5.

For advanced use, this can be used to control the index of refraction (IOR). We have not found this to be necessary for 99% of Materials. Below are Specular values based off of measured IOR.

**Measured Specular Values:**

| Material | Specular |
| --- | --- |
| Glass | 0.5 |
| Plastic | 0.5 |
| Quartz | 0.570 |
| Ice | 0.224 |
| Water | 0.255 |
| Milk | 0.277 |
| Skin | 0.35 |

_Specular values from 0 to 1_

1. ![Step 1](https://dev.epicgames.com/community/api/documentation/image/709cf3ac-39f3-4fab-9c39-b503c2c52706)
2. ![Step 2](https://dev.epicgames.com/community/api/documentation/image/fa0107fe-2d0c-4cea-b887-eb0532220bf3)
3. ![Step 3](https://dev.epicgames.com/community/api/documentation/image/0d9b4db3-16ae-43db-be4b-840adb1bf66b)
4. ![Step 4](https://dev.epicgames.com/community/api/documentation/image/26556a7a-0ee0-45b5-ae74-5c54e5d484b7)
5. ![Step 5](https://dev.epicgames.com/community/api/documentation/image/f351dc31-ce24-4a3c-acd1-c88794aee58a)
6. ![Step 6](https://dev.epicgames.com/community/api/documentation/image/1d52da21-5a5f-4109-9399-754121349de6)
7. ![Step 7](https://dev.epicgames.com/community/api/documentation/image/8f2783c8-1dbc-45d6-b4f5-dc974fd561d1)
8. ![Step 8](https://dev.epicgames.com/community/api/documentation/image/25c00bd3-da4b-4a04-bb51-71ec582607b1)
9. ![Step 9](https://dev.epicgames.com/community/api/documentation/image/2809936a-f801-42d5-8426-57002d4207b5)
10. ![Step 10](https://dev.epicgames.com/community/api/documentation/image/8fb3526b-08e6-4741-b180-132cb28c94e0)
11. ![Step 11](https://dev.epicgames.com/community/api/documentation/image/27d44459-3607-4a86-b2f9-7d0acdf82fc6)

![Image](https://dev.epicgames.com/community/api/documentation/image/e307d0fc-894a-45a4-b5ac-8105505077cd)

*Example measured Materials. Top: Charcoal, fresh concrete, worn asphalt. Bottom: Copper, iron, gold, aluminum, silver, nickel, titanium*

## References

**1**. Lagarde, [Feeding a physically based shading model](http://seblagarde.wordpress.com/2011/08/17/feeding-a-physical-based-lighting-mode/)

**2**. Karis, [Real Shading in Unreal Engine 4](https://de45xmedrsdbp.cloudfront.net/Resources/files/2013SiggraphPresentationsNotes-26915738.pdf)

**3**. Burley, [Physically-Based Shading at Disney](http://blog.selfshadow.com/publications/s2012-shading-course/burley/s2012_pbs_disney_brdf_slides_v2.pdf)

**4**. Smits, [Reflection Model Design for WALL-E and Up](http://blog.selfshadow.com/publications/s2012-shading-course/smits/s2012_pbs_pixar_model_slides_v2.pdf)

**5**. Hable, [Everything is Shiny](http://filmicworlds.com/blog/everything-is-shiny/)
