# Global Illumination

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/global-illumination-in-unreal-engine

> Application Version: 5.8

**Global illumination** (sometimes referred to as indirect lighting and indirect illumination) simulates lighting interactions with geometry and material surfaces to add accurate lighting to scenes. Global illumination also takes into account absorption and reflectiveness of the materials in which it interacts.

Simulating the way in which light behaves in a 3D world is handled in one of two ways: using lighting that supports movement and interaction, or precomputed lighting that doesn't require scenes to be overly dynamic or interactive with lighting.

Unreal Engine provides multiple lighting paths to choose from for global illumination solutions, and often they are not exclusive to one another and can be seamlessly blended. For example, it is possible to have both dynamic lighting and baked lighting within the same scene.

For comparison, the list below highlights some of the benefits of choosing a precomputed or dynamic global illumination path for your project:

| Ideal for scenes where lighting doesn't need to change. Performance costs are relative to the memory required to load and store the lightmap textures. Quality and accuracy of results is set by the texture resolution of the lightmap texture being baked and applied to geometry. Supports Static Mesh and BSP geometry by default. Static Meshes require setting up a Lightmap UV to store lighting data. Can be used in combination with dynamic lighting. | Ideal for times where lighting needs to change, such as turning a light on or off, or a time-of-day system. Large, open-world environments present impractical requirements for baked lighting (even without a time-of-day system). Bake times, memory usage, texture storage and playback are considerable factors to use dynamic GI. Performance costs can be significantly more expensive to calculate in real-time depending on the method being used. Quality and accuracy is often traded with performance. Some Dynamic GI methods are limited by real-time usage. Supports all geometry types by default. Can be used in combination with precomputed lighting. |
| --- | --- |

## Precomputed Global Illumination

The light baking system in Unreal Engine computes lighting data on the CPU, or GPU, using the Lightmass Global Illumination system. This method of precomputing lighting is used to achieve high-quality results that aren't compromised by real-time limitations by storing the information in textures that are then applied to geometry. This method of lighting cannot be changed dynamically and is ideal for projects where lighting doesn't need to change, or for mobile projects where dynamic lighting is limited.

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "Projects created without a template have static lighting turned off, so you can't build lighting in them until you enable <strong>Allow Static Lighting</strong> in <strong>Project Settings &gt; Engine &gt; Rendering</strong> and restart the editor. World Partition levels also turn off precomputed lighting by default.",
      "settings": {
        "is_hidden": false
      }
    }
  ],
  "settings": {
    "is_hidden": false
  }
}
```

- **CPU-based Lightmass** uses the CPU with a separate program called [Unreal Swarm](https://dev.epicgames.com/documentation/unreal-engine/unreal-swarm-in-unreal-engine?application_version=5.8) to compute and generate lighting data. This method can use a single machine or distribute lighting data to build farms.
- **GPU-based Lightmass** is a plugin that uses your machine's GPU to compute and generate lighting data. It requires DirectX 12 and a GPU that supports hardware ray tracing.

### Precomputed Global Illumination Methods

- [Related Document](en-us/unreal-engine/cpu-lightmass-global-illumination-in-unreal-engine.md)

- [Related Document](en-us/unreal-engine/gpu-lightmass-global-illumination-in-unreal-engine.md)

### Precomputed Global Illumination Supporting Topics

- [Related Document](en-us/unreal-engine/indirect-lighting-cache-in-unreal-engine.md)

- [Related Document](en-us/unreal-engine/volumetric-lightmaps-in-unreal-engine.md)

- [Related Document](en-us/unreal-engine/lightmass-portals-in-unreal-engine.md)

- [Related Document](en-us/unreal-engine/unreal-swarm-in-unreal-engine.md)

- [Related Document](en-us/unreal-engine/lightmass-basics-in-unreal-engine.md)

- [Related Document](en-us/unreal-engine/using-precomputed-lighting-scenarios-in-unreal-engine.md)

## Dynamic Global Illumination

The dynamic global illumination methods in Unreal Engine provide real-time scalable solutions for dynamic indirect lighting in your projects. This means being able to place, move, and light objects in the world without additional costs of baking lighting or having additional set up. Dynamic indirect lighting also means being able to accurately simulate time-of-day transitions or something as simple as turning a light on and off and having light bounce and reflect accurately.

![lumen-global-illumination](https://dev.epicgames.com/community/api/documentation/image/056f2d08-5e23-4900-b4b0-952628b83748)

- **Lumen** is a fully dynamic global illumination and reflection system that is designed for next-generation consoles. It is the default dynamic global illumination system and uses multiple ray tracing methods to solve global illumination and reflections at scale.

### Dynamic Global Illumination Topics

- [Related Document](en-us/unreal-engine/lumen-global-illumination-and-reflections-in-unreal-engine.md)

- Related Document

- [Related Document](en-us/unreal-engine/hardware-ray-tracing-in-unreal-engine.md)
