# X-Rite AxF as Substrate Materials

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/xrite-axf-as-substrate-materials-in-unreal-engine

> Application Version: 5.8

Learn how to export and import AxF materials as Substrate materials.

Work with measured materials created with X-Rite tools (.axf files) by importing them as Substrate-based materials. The X-Rite **Pantora** plugin provides a way to work effectively with real-world material data by leveraging Substrate to enhance rendering of materials that feature clear coat, sheen, alpha transparency, displacement, and Parallax Occlusion Mapping.

X-Rite collaborated in the development of the Pantora plugin and Interchanges plugin to improve the usability of Substrate materials and achieve high visual fidelity. These plugins also address the limitations of Unreal Engine’s (UE) current AxF importer—which often produces overly complex material graphs and leads to suboptimal results.

The following workflows integrate directly with Pantora exports for ease of use. You can batch-export AxF materials and import them into UE with minimal setup, bridging material measurement, authoring, and real-time visualization.

## Download the Pantora Plugin

Download the **AxF Plugin for Unreal Engine v0.1.0** to export data used to create Substrate graphs. You can download the latest plugin version from the X-Rite site [here](https://www.xrite.com/service-support/downloads/p/pantora_unrealengine_plugin_0_1_0).

> [!WARNING]
> The plugin has the following system requirements:
>
> - Windows 11
> - Unreal Engine 5.6 or later

### Limitations

Currently the Pantora plugin only supports AxF’s **GGX SVBRDF** materials, including alpha transparency, displacement (where applicable), and the clear-coat and sheen extensions.

![An example of GGX SVBRDF materials supported materials.](https://dev.epicgames.com/community/api/documentation/image/30df02b9-ca1c-4732-8317-d065559a31b3)

_Supported GGX SVBRDF materials_

It also supports the **CPA2** representation, however, metal flakes (glints) are not available at this time.

![An example of the CPA2 supported materials.](https://dev.epicgames.com/community/api/documentation/image/120d9947-7d66-4948-a8b7-4f5c198b4d7d)

_Supported CPA2 format._

> [!NOTE]
> The legacy SVBRDF model based on the Ward BRDF isn't supported. Volumetric materials, defined by spectral scattering and absorption coefficients, are currently out of scope but may be considered in a future release.

## Pantora Set Up

The Pantora plugin must have specific project settings and plugins enabled in UE to create Substrate based materials.  Follow the steps below to enable the specific project settings and plugins to work with Pantora.

### Enable Substrate Settings

- From **Project Settings** enable the following **Substrate** settings. Without these settings you won't be able to import files using the Pantora plugin.

![An example of the necessary Substrate settings that need to be enabled: Substrate materials, Adaptive GBuffer, 4 Substrate Closure Per Pixel, Min of project's platform's closure count, 180 Bytes Per Pixel, Substrate Opaque material rough refraction, Substrate translucent material rough refraction, and Substrate advanced visualization shader.](https://dev.epicgames.com/community/api/documentation/image/c3db5a31-c5d1-46e6-bb7f-1eb6317a513f)

### Enable Engine Rendering Settings

- From **Project Settings** > **Engine - Rendering** enable **Order Independent Transparency**. This is necessary for materials that contain alpha, such as textiles and woven fabrics

![Enable the Engine - Rendering project setting Enable Order Independent Transparency experimental.](https://dev.epicgames.com/community/api/documentation/image/e2cd1c7f-5e8a-434f-b3f4-1e9175a9d43f)

> [!WARNING]
> When Order Independent Transparency isn't enabled, materials that make use of alpha transparency do not render correctly:
>
> ![An example of improperly rendered materials.](https://dev.epicgames.com/community/api/documentation/image/b9ffc727-7293-4d58-ae01-c6f3483c0632)

### Enable the Interchange AxF Plugin

- From the **Edit** menu select **Plugins** > **Interchange AxF**.

![Image](https://dev.epicgames.com/community/api/documentation/image/2dc1b8dc-68a3-4eb2-9fee-b1bc2e445fc7)

## Importing AxF Materials as Substrate Materials

Importing X-Rite AxF materials as Substrate-based materials provides a way of preserving the measured appearance of `.axf` files using UE’s native rendering architecture. GGX SVBRDF and CPA2 AxF material representations are necessary for an accurate reproduction of real-world materials such as automotive paints, textiles, leathers, and interior surfaces. AxF parameters map to curated Substrate master materials, ensuring compatibility with Lumen and Path Tracing.

Imported materials expose controls for scale, rotation, alignment, and triplanar projection, providing a way for fast adaptation to production assets while preserving physical characteristics. This replaces the legacy AxF importer’s complex graphs with standardized Substrate master materials, resulting in cleaner content, predictable performance, and consistent behavior across rendering paths and platforms.

### Using Pantora to Import Materials

To import AxF materials into UE, you’ll follow the basic workflow:

- Select and inspect your materials for import in Pantora.
- Export intermediary files along with textures as `.axf2ue`.
- Import `.axf2ue` files into UE.

![Image](https://dev.epicgames.com/community/api/documentation/image/d5618af1-fcdc-4c74-b735-7d30e22aa517)

> [!NOTE]
> This plugin is different from the existing AXF Importer plugin that ships with Unreal Engine. If you import `.axf` files directly into your project, you're using the wrong plugin and won't achieve the expected results using the workflows outlined in this document.

### Exporting .axf2ue Files from Pantora

1. Open the **Pantora** plugin.
2. Select **Export** from the project menu.
3. Select a set of materials for exporting. > [!TIP] > You can also select materials from the material tray.
4. Select a destination folder on your PC.
5. Select **Export** from the **Start Export** section (section 5) of the page.

![Image](https://dev.epicgames.com/community/api/documentation/image/38576c2f-a712-4fc5-a768-67ae2ba5c1fa)

### Import .axf2ue Files in UE

To import the `.axf2ue` files into your project use one of the following methods:

- Drag and drop the `.axf2ue` files into the content browser.

- Click **Import** on the content Browser menu and select which materials to import.

![An example of importing AxF materials using the Import button on the content browser.](https://dev.epicgames.com/community/api/documentation/image/a33d2786-838c-4db4-945f-5b71af366507)

_Importing AxF materials_

> [!NOTE]
> While materials import, the Interchange dialog opens. Select **Import** to dismiss the dialog window.
>
> ![Image](https://dev.epicgames.com/community/api/documentation/image/fe482065-401a-495e-9024-2d9b120ef31c)

When the files successfully import, they appear in the content browser:

![An example of a successful import of .axf files.](https://dev.epicgames.com/community/api/documentation/image/ac4ba4c8-389b-4b9c-8d22-3b4fcbc7e590)

_Master materials_

### Batch Exporting .axf2ue Files

For automated workflows, use the command-line tool `AxF2Textures` to batch export `.axf` files to `.axf2ue` using the same export logic as Pantora.

> [!TIP]
> The command-line tool also supports the **Substrate Resource Exporter**, which prepares materials for UE's AxF import pipeline.

To export a material for UE:

- `AxF2Textures --in "Path/To/Material.axf" -t SubstrateResource`

The Substrate exporter supports an optional flag:

- `--approximate-carpaint-color-table`

This command approximates car paint color travel using two primary hues mapped to Substrate’s FlipFlop material node. It’s similar to selecting FlipFlop as the color table format in Pantora.

For full usage info, run:

- `AxF2Textures --help`

## AxF to Substrate Materials Conversion

UE doesn’t render raw AxF data directly. Instead, AxF shading model parameters and textures are fitted to the Substrate shading model during export from Pantora.

The UE plugin doesn’t perform additional fitting; it simply reads the parameters from the `.axf2ue` file and maps them to predefined Substrate master materials included with the Interchange plugin.

![Master Materials included with the Interchange AxF Content plugin](https://dev.epicgames.com/community/api/documentation/image/4a9e0e47-07cf-4606-b0f3-40481f641ebc)

_Master Materials included with the Interchange AxF Content plugin_

![SVBRDF Substrate Graph](https://dev.epicgames.com/community/api/documentation/image/725ba403-f296-4a18-9a7a-85d26f523f9a)

_SVBRDF Substrate Graph_

![SVBRDF Substrate Material Instance](https://dev.epicgames.com/community/api/documentation/image/8b870f26-1312-4ffd-8990-d4d6833b4016)

_SVBRDF Substrate Material Instance_

Unlike approaches that implement AxF shading models as custom shaders (for example, VRED or V-Ray), this method leverages Unreal Engine’s standard Substrate system, ensuring compatibility with Path Tracing, VR, and other rendering platforms.

As a result, minor rendering discrepancies compared to Pantora’s reference rendering are expected, but the workflow benefits from full integration into Unreal Engine’s native rendering architecture.

### Special Features

#### Material Scale & Alignment

The materials provide utility features to change its scale, rotation, and option to triplanar projection.  It supports all map types that might be used by the imported material (albedo, roughness, normal, and so on.)

![AxF materials support all map types that might be used by the imported material (albedo, roughness, normal, and so on.)](https://dev.epicgames.com/community/api/documentation/image/7a233601-ec56-4dcd-8f52-1e56504c1d9e)

_Map types_

#### Relief Mapping (Normal Map, Parallax Occlusion)

Normal Maps and POM are supported by the Interchange plugin.

![A material example utilizing Normal Maps and POM.](https://dev.epicgames.com/community/api/documentation/image/ac153eac-4552-4a26-839c-b8736d3d566b)

_Normal Map and Parallax Occlusion_

![An example of the Normal and Parallax Occlusion settings used in the material above.](https://dev.epicgames.com/community/api/documentation/image/a788a0f6-adc1-4e73-84a7-afdcd436aae9)

Nanite Displacement was deliberately avoided. Given the typical scale of these materials (~10 cm × 10 cm), Nanite Displacement would introduce unnecessary memory overhead and complexity for relatively small surface detail.

## Example Results

![Image](https://dev.epicgames.com/community/api/documentation/image/1f17fa5d-14f9-49b3-bfc1-399d8c023eca)

![Image](https://dev.epicgames.com/community/api/documentation/image/59137854-b094-44d5-9a9f-715680f890d0)

![Image](https://dev.epicgames.com/community/api/documentation/image/1f94b961-4be1-4f01-a198-ec7ab5c33bdd)

![Image](https://dev.epicgames.com/community/api/documentation/image/340bc93e-ddbf-4dfb-a4ec-7bba3654ecb1)

![Image](https://dev.epicgames.com/community/api/documentation/image/71f05cf9-a1b8-4fda-b8b2-735bba87f539)

![Image](https://dev.epicgames.com/community/api/documentation/image/034ed5a7-2434-445d-9c6c-753a891f11d1)

![Image](https://dev.epicgames.com/community/api/documentation/image/2231cea7-7d63-44c8-a7d1-8638bf79739a)
