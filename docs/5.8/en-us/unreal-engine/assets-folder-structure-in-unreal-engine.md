# Assets Folder Structure

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/assets-folder-structure-in-unreal-engine

> Application Version: 5.8

A reference guide for organizing your In-Camera VFX project's Asset files in the Content Browser.

![The recommended Assets folder structure in the Content Browser](https://dev.epicgames.com/community/api/documentation/image/84d3cede-9ed9-4ceb-b25f-dcfde33b633c)

The **Assets** folder typically contains all Assets for creating Characters, Environments, and FX - Meshes, like Materials, Textures, Blueprints, and other source files. Level Assets are not included here.

Each subfolder contains the appropriate source files for that Asset. For example, the Chr folder contains Character Asset subfolders, one per Character used. Each contains that Character's source Assets, that is, Blueprints, Skeletal Meshes, Skeletons, Animations, Materials, and so on.

The following list is how the Assets were categorized for the [In-Camera VFX Production Test](incamera-vfx-production-test-sample-project-for-unreal-engine.md) project, expanded to include a few Asset types that were not used in that project. It's unlikely for any given project to use all possible Asset types.

- Vegetation Tree\_A SM\_Tree\_A MI\_Tree\_A T\_Tree\_A\_BaseColor
- Rocks Rock\_A BP\_Rock\_A SM\_Rock\_A MI\_Rock\_A T\_Rock\_A\_BaseColor Rock\_B Pebble\_A
- Chr Backpacker\_A BP\_Backpacker\_A SK\_Backpacker\_A SKEL\_Backpacker\_A MI\_Backpacker\_A T\_Backpacker\_A\_BaseColor ABP\_Backpacker\_A\_Livelink ABP\_Backpacker\_A\_Game Animations A\_Backpacker\_A\_Run A\_Backpacker\_A\_Idle

![First part of the recommended Asset folder structure](https://dev.epicgames.com/community/api/documentation/image/ca7ced01-620c-4820-8613-2789bbb3b188)

_A diagram showing the first part of the recommended Asset folder structure for your project in the Content Browser._

- FX Birds\_A BP\_Birds\_A FXS\_Birds\_A\_(DescA)\_A FXS\_Birds\_A\_(DescB)\_A Emitters FXE\_Birds\_A\_(DescA)\_A
- Decals MI\_Caustic\_A\_Decal T\_Caustic\_A\_M
- HDRs HDR\_NightSky\_A HDR\_CitySky\_D
- IES TLP\_Arri750Plus\_A TLP\_Arri750Plus\_B
- OCIO (Stage Name) OCIO\_(Stage)\_A OCIO\_(Stage)\_B LUTS (Description).spi1d (file explorer only) > [!NOTE] > OpenColorIO `.spi1d` files do not show in the Content Browser, only in the File Explorer. Refer to the [OpenColorIO](working-with-media/managing-color/OpenColorIO/) documentation for more information.
- MasterMaterials Ground\_A M\_Ground\_A T\_Ground\_A\_BaseColor MI\_WetGround\_A Textures
- Props\*
- Landscapes\*
- Vehicles\*
- Other\*

\* Not used for the In-Camera VFX Production Test.

![Rest of the recommended Asset folder structure](https://dev.epicgames.com/community/api/documentation/image/12a36e3f-3c4b-4a26-9d6e-513d50b90295)

_A diagram showing the rest of the recommended Asset folder structure for your project in the Content Browser. It links back to the first part at the top._
