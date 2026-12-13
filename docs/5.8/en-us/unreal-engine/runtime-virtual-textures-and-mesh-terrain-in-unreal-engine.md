# Runtime Virtual Textures and Mesh Terrain

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/runtime-virtual-textures-and-mesh-terrain-in-unreal-engine

> Application Version: 5.8

An overview of using runtime virtual textures with mesh terrain.

Setting up functional runtime virtual textures (RVT) on mesh terrain requires a few steps:

- Create RVT assets.
- Create RVT volumes in the level.
- Add a RVT transformer to the transformer pipelines assigned in the mesh partition definition.

## Create RVT assets

In the Content Browser, create your RVT assets for the mesh partition to use:

![Create RVT assets in the Content Browser](https://dev.epicgames.com/community/api/documentation/image/9d4878f7-8a2f-4c07-9ee9-fa6c5d0915d4)

## Create RVT Volumes

In your level, create RVT volumes.

![Create RVT volumes](https://dev.epicgames.com/community/api/documentation/image/6cbf70e9-aff3-4061-bbcf-0ea572bdc74b)

![RVT volumes in the outliner](https://dev.epicgames.com/community/api/documentation/image/acfe41eb-0135-4f63-b2f7-9172956ca4c4)

Link your RVT assets from the Content Browser to your RVT volume in the level:

![Link RVT assets to RVT volume](https://dev.epicgames.com/community/api/documentation/image/31e257ae-86d4-4cb1-ba38-7ccbe3694878)

#### Add RVT Transformer to the Transformer Pipelines

You need to add a RVT transformer for the transformer pipelines on your mesh partition definition.

That means adding it to transformer pipelines in both the Build and Preview settings.

![Add RVT transformers to the Build and Preview pipelines.](https://dev.epicgames.com/community/api/documentation/image/f5a9a5bc-26a6-4b72-bb67-8bd863538d8b)

Here’s an example of a Preview transformer pipeline which contains a RVT transformer. It has 3 elements to point to RVT assets in the content browser.

![RVT transformer in Preview transformer pipeline](https://dev.epicgames.com/community/api/documentation/image/4c7d1f95-d912-4337-afa1-642399c924af)
