# How to Use the ML Deformer

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/how-to-use-the-machine-learning-deformer-in-unreal-engine

> Application Version: 5.8

Train machine learning mesh deformation models for skinned characters using the ML Deformer.

Creating accurate, non-linear deformer systems for skinned [Skeletal Mesh](working-with-content\SkeletalMeshes) objects is a complex and computationally-intensive process, especially when calculating these deformation simulations in real-time. Using **Unreal Engine**’s **Machine Learning** (**ML**) **Deformer** Framework, you can train a ML Deformer Model, using externally pre-generated mesh deformation simulation data, to make Morph Target selections in order to approximate high quality mesh deformations at runtime. This workflow greatly improves the quality of in-game mesh deformations without the computational cost of real-time deformation generation.

This document provides an example workflow of generating mesh deformation simulation data in Autodesk Maya, and then using that data in Unreal Engine to train the **Neural Morph ML Deformer Model** to generate a set of Morph Targets that the framework can use to make selections in order to approximate a character's mesh deformations at runtime.

For a more comprehensive overview and reference of the ML Deformer Framework, Editor, and ML Deformer Models, see the following documentation:

- [ML Deformer Framework](ml-deformer-framework-in-unreal-engine.md) — Use the ML Deformer Framework to train Models to make high quality character mesh deformation selections at runtime.

#### Prerequisites

- The **ML Deformer Framework** is a [Plugin](understanding-the-basics/customizing-unreal-engine/working-with-plugins) and must be enabled prior to use. Navigate in the Unreal Engine menu to **Edit > Plugins**, locate **ML Deformer Framework** in the **Animation** section, and enable it. After enabling the plugin, you will need to restart the editor.

![ml deformer framework plugin](https://dev.epicgames.com/community/api/documentation/image/9cebb68c-7e37-4001-9d2f-147b99a341e1)

- The **ML Deformer Neural Morph Model** is a [Plugin](understanding-the-basics/customizing-unreal-engine/working-with-plugins) and must be enabled prior to use. Navigate in the Unreal Engine menu to **Edit** > **Plugins**, locate **ML Deformer Neural Morph Model** in the **Animation** section, and enable it. After enabling the plugin, you will need to restart the editor.

![ml deformer neural morph model plugin](https://dev.epicgames.com/community/api/documentation/image/bddcc481-567c-4c41-8a66-c6d71156039c)

- In order to generate the necessary mesh deformation data needed to train the ML Deformer model, you must have access to a robust Digital Content Creation (DCC) tool such as **Autodesk Maya**. We have provided a plugin for Maya that you can use to generate the necessary deformation data for the ML Deformer training process. However, the generated content could come from any DCC using a script that generates random poses and corrected mesh deformation data.
- You have a skinned character in both Unreal Engine and Autodesk Maya.

#### ML Deformer Models

The ML Deformer framework uses ML Deformer Models to train and drive skinned mesh deformations at runtime. This workflow uses the Neural Morph Model, you can optionally use a different model that better suits your project’s goals. Each model has benefits and specific use cases and can be accessed by installing their respective plugin. For more information about the different ML Deformer Models, see the [ML Deformer Models](ml-deformer-framework-in-unreal-engine.md#ml-deformer-models) documentation.

#### ML Deformer Example Content

Additionally, you can download the **Machine Learning** (**ML**) **Deformer Sample Project** that features a showcase of full body character mesh deformations using the ML Deformer system. The sample project includes an interactive cinematic of a [Control Rig](animating-characters-and-objects\ControlRig) driven animated character, that you can observe and compare linear skinned mesh playback against ML Deformer generated deformations. Additionally, you can manipulate the character using alternative animations, **Control Rig** edits, toggle clothing and skin visibility, and observe the effect of different ML Deformer Models in order to observe changes to the mesh and learn more about the ML Deformer system and capabilities.

You can download the [ML Deformer sample project](https://www.fab.com/listings/4c1f2eee-3004-4466-8c86-796e2e94d562) from Fab.

![ml deformer sample project in Fab](https://dev.epicgames.com/community/api/documentation/image/f0a15364-c624-4235-a7b6-9cbf531a443c)

## Autodesk Maya Plugin Setup

You will need to download and install the **ML Deformer Data Generation Maya Plugin**. To do this, first navigate to the [Maya ML Deformer - Data Generation Maya Plugin](https://www.fab.com/listings/c3b46f42-2563-4c17-83d9-e7b573974f5b) Fab listing and download the plugin. This workflow example uses the Epic Games developed Maya Plugin to generate random poses for our character. However, these generated random poses could come from any DCC. You can optionally write a script that generates random poses in other DCC applications as well.

![maya ml deformer data generation maya plugin in Fab](https://dev.epicgames.com/community/api/documentation/image/7a461947-1aca-4baa-a5b3-884562b23f4e)

When the plugin is installed, it will be located in the **Plugins** folder of your Unreal Engine install directory. By default, it is located under the following path:

`…\Engine\Plugins\Marketplace\MayaMLDeformer\Content\MayaMLDeformer.zip`

Unzip the contents of `MayaMLDeformer.zip` to `C:\Users\"user name"\Documents\maya\modules`.

> [!NOTE]
> If the `modules` folder does not exist, you can create it.

![file explorer maya modules ml deformer mod](https://dev.epicgames.com/community/api/documentation/image/c095554e-f2e7-486a-8b4e-4adc77a26501)

Now when you open Autodesk Maya, you should see **UE MLDeformer** in the main menu bar.

![ue ml deformer maya toolbar menu](https://dev.epicgames.com/community/api/documentation/image/5df0645a-13b6-4bbc-9641-6acb2744811e)

## Training Data Generation in Maya

The ML Deformer plugin creates training data for characters by setting procedural keyframes on bones that produce a useful data set for machine learning algorithms. To start the training data generation process, you must first open the tool.

In Maya's main menu bar, click **UE ML Deformer > Data Generator**, which will open the **Training Data Generation Setup** window.

![maya ue ml deformer data generator training data generation setup window](https://dev.epicgames.com/community/api/documentation/image/0cea1ea9-537c-4ba7-aa6e-6a11da37aa27)

Also import or open your skinned character in the Maya scene. For this example workflow, a [MetaHuman](https://docs.metahuman.unrealengine.com/en-US) is used.

![example skeletal mesh metahuman bone view maya](https://dev.epicgames.com/community/api/documentation/image/c35fb709-ec0c-4d12-848c-4127241f6d7a)

### Adding Bone Parameters

In order to train your joints, you must add a list of nodes and attributes to modify, along with the range of values that these attributes can adopt.

Select all of the mesh's Joints you want to add and click **Add (+)** in the **Parameters** section of the **Training Data Generation Setup** window.

![add bone parameter to training data generation setup using green add button](https://dev.epicgames.com/community/api/documentation/image/4bbe7857-ade0-4f06-99a0-b0121abc8f60)

After selecting **Add** (**+**) with the mesh's joints selected, the **Add Parameters** window will open, where you can further refine which joint attributes you want to use in the training. You can also click **Refresh** to refresh the parameter list with your current selection.

![add parameters maya window specify motion methods for data generation](https://dev.epicgames.com/community/api/documentation/image/d3090881-b6ed-402a-979a-578ad379650b)

Select the joint attributes you want to add as parameters, then click **Add Selected Parameters** to add them to the Training Data Generation Setup. In most cases, only the rotation attributes are necessary from joints.

![add parameters maya window specify rotation methods for data generation](https://dev.epicgames.com/community/api/documentation/image/4b92bcf2-f998-40d1-91a5-132bdf0ee79a)

> [!NOTE]
> You can use the **Attributes Filter** section to automatically refine and exclude attributes. Click **Add (+)** to add a new entry and name it according to the attributes you want to exclude. In this example workflow, add the following entries to the list: lockInfluenceWeights, scaleX, scaleY, scaleZ, translateX, translateY, translateZ, visibility, dropoff, and smoothness.
>
> ![add parameters maya window specify methods for the ignore list data generation](https://dev.epicgames.com/community/api/documentation/image/c44b8f6e-d4c1-4b12-b463-a782448d96a8)

### Configure Bone Parameters

With the attributes added, you will now need to configure the range of motion for each axis. This is done by selecting each attribute and specifying the **Minimum** and **Maximum** range of movement for that axis in the **Parameter Properties**. These values should be as realistic as possible, depending on the complexity and type of character. Defining this data is necessary for the accuracy and quality of the ML Deformer training process. The plugin will automatically initialize the values to the joint limits that are configured in Maya, if they are set up for that joint. You can also provide defaults for given parameter types.

![set minimum and maximum rotation values -45 and 45](https://dev.epicgames.com/community/api/documentation/image/1a11c6a4-0575-4a55-9e9f-6f743c7b37a6)

> [!NOTE]
> Correctly configuring these parameters can be time consuming, so we recommend you save your progress as a `.json` file by clicking **File > Save Config**.
>
> ![save config using file save config](https://dev.epicgames.com/community/api/documentation/image/2c05ff4f-6260-469e-806e-9ddebf6ca325)
>
> You can restore a saved configuration by selecting **File > Load Config**. Configuration files are based on node and attribute names, and can be used in any Maya scene with matching names.

### Configure Mesh

To finalize the training data, you must specify a **Base Mesh**, and optionally a **Target Mesh**.

The **Base Mesh** is the mesh bound to the skeleton, and is the same as the Skeletal Mesh asset used throughout Unreal Engine and will use linear skinning.

The **Target Mesh** is a separate mesh that contains the same vertices and topology as the Base Mesh, but is used for deformation. For example, the Target Mesh might use volume preservation techniques and muscle simulation to create realistic deformation. The target mesh can exist inside Maya, or it can be created in an external program such as Houdini. The Target Mesh is exported as an alembic cache `.abc`.

To specify your Base and Target Meshes, click **Add (+)** in the **Mesh Settings** area. A window will appear where you can click the **Select** button and specify each mesh, with the Target Mesh being optional unless you have it in your scene.

![select base mesh using add button](https://dev.epicgames.com/community/api/documentation/image/00ef6b55-4743-459a-beb0-7f57cc211001)

Select your meshes and click **OK** to add them to the Mesh Settings list.

![select base lod 0](https://dev.epicgames.com/community/api/documentation/image/45170f6e-4f1f-4375-a601-b08a499fe247)

> [!NOTE]
> If your Skeletal Mesh is composed of multiple meshes, you should add each individual mesh to the Mesh Settings list. Typically you would only need to do this if you are using [modular characters](working-with-modular-characters-in-unreal-engine.md).

### Start Pose Generation

Lastly, you must specify **Generator Settings** to determine the training length and configuration. A keyframe will be created for every attribute in the parameter list, for each **Num Poses**.

![select generator settings](https://dev.epicgames.com/community/api/documentation/image/1bc8b9d3-84f1-438a-a5a7-4c154dd9d1fd)

| Name | Description |
| --- | --- |
| **Num Poses** | The number of random poses to create, which creates animation for those frames. The recommended range is **5,000 - 25,000**, however in typical cases you can set this to **15,000**. > [!NOTE] > Training requires a large amount of data to give good results. Approximately 15,000 frames of animation data is expected to correspond with the default training settings in Unreal Engine. Although it is possible to train with smaller data sets, the results are likely to be worse. The higher the Num Poses value, the slower the training will be. You might want to start with smaller values like 5000 to see if you already get good results. |
| **Start Frame** | The frame number where the randomly generated poses will start. You can combine existing animation data with the generated frames by setting a value greater than 0. |
| **Active Parameters** | The amount of randomness of the pose between each frame. In most cases, you should set this to around **75%**, with higher values resulting in better quality. Setting this to **100%** can cause simulation issues, however. A value of 100 means that every attribute in the parameter list will be randomized every frame, where a value of 40 means that only 40% of the parameters are randomized per frame. |

Click **Generate** to start the training data generation process in Maya. If you are using a **Target Mesh** and **Target Alembic File**, then this process can take a very long time. Make sure you also have enough free disk space, as the Alembic file can become very large (around 50 to 100 gigabytes), depending on the vertex count and Num Poses setting.

![generate mesh deformations using generate button](https://dev.epicgames.com/community/api/documentation/image/ad053d67-0488-4e1e-8a3b-1815647cb256)

Once the training data is finished generating, you should now have an exported `.fbx` and `.abc` file if you specified a **Target Alembic File**.

![finished generating training data files saved to local computer](https://dev.epicgames.com/community/api/documentation/image/0b14e33b-03f2-462e-a127-2f542bc5bcbd)

> [!NOTE]
> Your FBX and Alembic files must contain the same number of frames, and each frame must correspond to the same skeletal pose.

## ML Deformer Asset Setup in Unreal Engine

You can now bring your completed training files into Unreal Engine.

### Import Alembic File

Start by importing the `.abc` file that you either created in the training process, or in a different external deformer tool. In the **Content Browser**, click **Import**, then select your `.abc` file and click **Open**.

![import alembic file to Unreal Engine using the import button](https://dev.epicgames.com/community/api/documentation/image/4b0a1950-a3a0-4a1b-b4f7-a70e74d5f797)

In the import settings dialog window, set the following parameters for the import:

- Set **Import Type** to **Geometry Cache**.
- **Disable Flatten Tracks**. This is required in order to match FBX meshes with the Alembic Geometry Cache tracks. If you have just a single mesh, you can keep Flatten Tracks enabled, but are not required to do so. It is important that your Alembic Track names start with the same name as the name you see in the outliner in Maya.
- Set **Compressed Position Precision** to **0.001** to ensure greater accuracy. If you keep the default, the ML Deformer may learn errors introduced by compression.
- **Enable Store Imported Vertex Numbers**. This is required in order to match vertices between the Skeletal Mesh and the Geometry Cache. If you forget to do this the ML Deformer editor will show you a warning, and you will have to re-import the Geometry Cache again.

![set alembic cache import option in Unreal Engine](https://dev.epicgames.com/community/api/documentation/image/45203567-decb-4b57-89a1-537e7ca89e94)

Once these parameters are set, click **Import** to import the geometry cache. This process can take a very long time due to the size of the alembic file.

### Import Trained FBX

Next, you will need to import the FBX file that was created from the Maya training data. In the **FBX Import Options** dialog window, set the following parameters for the import:

- If you have already imported your character into Unreal Engine, set the **Skeleton** field to use the skeleton of the character.
- **Enable Import Animations**.
- Set **Animation Length** to **Exported Time**.

![set fbx import option in Unreal Engine](https://dev.epicgames.com/community/api/documentation/image/bd443119-fa43-40d0-8fa3-874e87486158)

Once these parameters are set, click **Import** to import the FBX. This process can take a very long time due to the size of the FBX file.

### Create ML Deformer Asset

Next, you must create the **ML Deformer Asset** in order to contain and correlate both the Alembic and FBX sequences. In the **Content Browser**, use **Add (+)** to select **Animation > Deformers > ML Deformer**. **Name** and open the asset.

![create ml deformer asset using add animation deformers ml deformer](https://dev.epicgames.com/community/api/documentation/image/8e2e81d0-8d7f-443d-9272-105e705a53d3)

After opening the ML Deformer asset, you can select the data model for the asset that is used to train your character's mesh deformations. The model selected will have the most substantial impact on your final results.

| ML Deformer Model | Description |
| --- | --- |
| **Neural Morph Model** (**NMM**) | This model works best when working with flesh-like meshes and general deformation such as volume preserving deformation or other correctives. It is recommended to use this model by default. |
| **Nearest Neighbor Model** (**NNM**) | This model is designed to work best for cloth deformations. > [!NOTE] > For more information about the Nearest Neighbor Model, see the [Nearest Neighbor Mode EDC blog post](https://dev.epicgames.com/community/learning/tutorials/2lJy/unreal-engine-nearest-neighbor-model). |
| **Vertex Delta Model** (**VDM**) | This model is an example model that you can use to learn how to create your own deformer model. > [!WARNING] > This model should not be used in production. |

Make sure the **Neural Morph Model** is selected, using the drop down menu, and ensure the ML Defromer Mode is set to **Training**.

![select the neural morph model and training modes for the ml deformer asset](https://dev.epicgames.com/community/api/documentation/image/8242f7fa-3b93-44f5-aae8-7700b8eda13d)

In the **Details** panel of the **ML Deformer Editor**, assign both the Skeletal Mesh of your character and the imported trained FBX Animation Sequence to their respective properties. This will cause the mesh to appear under the **Training Base** viewport label.

![select skeletal mesh and generated animation sequence in the ml deformer assets details panel](https://dev.epicgames.com/community/api/documentation/image/7943c5cf-ffe8-4c75-bc7b-46c5a64a6865)

Also assign the imported Geometry Cache asset from the Alembic file to the **Geometry Cache** property. This will cause the target mesh to also appear in the viewport under the Training Target label.

![select geometry cache asset in the ml deformer assets details panel](https://dev.epicgames.com/community/api/documentation/image/6634c808-8cd9-4e35-8cc8-55b979649850)

A green debug render will appear over the Training Base model's mesh. This render represents the deltas, or differences, between the base and target mesh. Ensure the render looks correct, as the deformer model will learn from these deltas during training. If your target mesh is rotated or otherwise offset from to your training base, you can use the **Alignment Transform** to align them. They do not need to overlap, only the rotation and scale needs to match.

Dragging on the timeline playhead will scrub both sequences together, so that you can verify their animation poses are matching. Make sure the green debug render (deltas) looks correct every frame that you preview.

[Video: V_zPBcvl](https://dev.epicgames.com/community/api/cms/videos/V_zPBcvl/embed.html)

## Training the Mesh Deformation

After creating and setting up the ML Deformer asset with the Neural Morph Model training data model, you can set up inputs to influence and control the results of the trained mesh deformations.

### Set Inputs and Outputs

Using the **Inputs and Outputs** section of the ML Deformer asset's **Details** panel, you can specify bones or curves from the mesh's Skeleton you want to reference to better train the model. The ML Deformer will use the rotations of the selected bones, or the deltas of the curves, to learn how to deform the mesh.

> [!NOTE]
> When using bone inputs, it is recommended to exclude **twist** and **roll** rotations as well as other helper bones from the training. Additionally, deformation training only uses the specified bone's rotation values, so bone **translation** or **scale** data does not influence training results. Your skeleton can still contain those kinds of helper bones in areas where the ML Deformer has a hard time approximating the target deformation.

You can manually assign bones in the **Bone Include List** property using (**+**) Add, and selecting bones using the drop down menu.

Alternatively you can use the **Animated Bones Only** button to automatically populate the Bone Include List property with all of the Skeletal Mesh's bones that contain animation data.

![select animated bones in the ml deformer assets details panel](https://dev.epicgames.com/community/api/documentation/image/7cf53168-7d88-423d-a2a5-df19bb0c2759)

However, if you do not remove any bones from the automatically generated list, all bones in the skeleton will be used as inputs. Generally, this does not result in the best deformation results, so it is recommended that you only designate the minimum set of bones on which your deformation depends.

> [!NOTE]
> For example, you may want to exclude the finger bones from the **Bone Include List**, in order to not perform complex mesh deformations of the hands. Complex deformations on smaller parts of the body, such as hands or feet, have little effect on the overall results of the mesh's appearance, and can be computationally and resource expensive. Linear skinning is still performed on the mesh in conjunction with the ML Deformer, so bones excluded from the Bone Include List will still deform as usual.

Similar to bone inputs, you can also provide a set of input [curves](animation-curves-in-unreal-engine.md) to influence the mesh deformation training. Using Curves you are able to influence the deformation training using data other than bone rotations. For example, curves can be useful when dealing with facial animations, where a curve value is used to control how open or closed an eye-lid is, or how much the left inner eyebrow is raised.

### Set Bone and Curve Groups

The **Local Mode** of the Neural Morph Model primarily looks at deformations caused by individual bones. This can cause some issues when deformations in certain parts of the mesh depend on the multiple bones or curves. For example, the area on the back of a character could be influenced by both left and right clavicle bones.

To accommodate for this, the Neural Morph Model in Local Mode supports the use of **Bone Groups** and **Curve Groups**. You can use these groups to create sets of bones or curves that work together to create a more realistic deformation. For example, when creating a Bone Group to accommodate for a character's clavicle, you can use (**+**) **Add** to create a new bone group and select the **Upper Arm** and **Spine** bones using the drop down menu.

Here is an example image showing a bone group that consists of the left and right thigh bones.

![example bone group](https://dev.epicgames.com/community/api/documentation/image/ed74c023-a60d-4b97-a8d0-206ac1179600)

Each bone or curve group generates the same number of morph targets as defined by the **Num Morph Targets Per Bone/Curve** property.

### Train the Model

In the ML Deformer Editor's **Details** panel, set the Training Settings's Mode property to **Local**.

> [!NOTE]
> By default the Mode property will be set to Local when creating a new ML Deformer asset using the Neural Morph Model.

![set the training mode to local in the detail panel](https://dev.epicgames.com/community/api/documentation/image/49bbd0f2-d337-41b8-889b-b75cae330d6b)

The Training Settings **Mode** can drastically change the way the deformer operates and what types of deformation can be used. When training a deformer model you can select from the following modes:

| Training Settings Mode | Description |
| --- | --- |
| **Local** | This mode is optimized to learn deformations around individual joints, and requires the least amount of training data. This option should be used by default unless you encounter difficulty reconstructing the training data. Each bone or curve will create a set of morph targets in this model. The total number of morph targets generated will be: `(num_bones + num_bone_groups) * num_morphs_per_bone_or_curve + (num_curves + num_curve_groups) * num_morphs_per_bone_or_curve + 1` The `+ 1` at the end is just one morph target that is always created and is used for normalization of the data. This is always the first morph target in the list of generated morph targets. The Local mode can handle structured data, such as structured ROM's better than the **Global** mode. |
| **Global** | This mode learns deformation from coordinated movement of multiple joints, but requires more training data. This mode acts similar to the Local mode, but acts like all bones are in one big bone group. This works best with randomized poses as training data. |

After setting the Training Settings Mode, select the **Train Model** button in the ML Deformer Editor toolbar to start training.

> [!WARNING]
> Depending on the complexity of your mesh and training data, this process can take a long time.

![use the train model button to train the ml deformer asset](https://dev.epicgames.com/community/api/documentation/image/d6c331f1-3776-4a38-bbd7-e188e7e20e6d)

After the training process of the model is complete, you can use the properties contained within the ML Deformer asset's **Compression** settings, located in the **Details** panel, to reduce the overall memory usage and improve the performance of the deformer asset.

![set the ml deformer compression settings in the details panel](https://dev.epicgames.com/community/api/documentation/image/340a5d73-2244-408b-ae73-3522d9e2b356)

Here you can reference a list of the Compression settings, and a description of their functionality:

| Property | Description |
| --- | --- |
| **Delta Zero Threshold** | You can use this property to set a threshold, in centimeters (**cm**) to ignore deltas with a length below the set value. These small deltas may not have a large impact on the visual deformation quality, when training the model. The set value will remove all deltas with a length smaller than the given value, and can significantly reduce the amount of memory required as well as increasing GPU performance of your project. Higher values will cause more deltas to be removed, while smaller values will ignore fewer deltas. A value of 0 will use all deltas, so will give the maximum quality, but also using the most amount of memory and with the slowest performance. It is recommended to increase this value as much as possible while retaining the visual fidelity of your deformation goals. > [!NOTE] > Setting a functional value for this property will have one of the most significant effects on the runtime performance and memory of your project when using ML Deformer assets. |
| **Compression Level** | You can use this property to compress the ML Deformer asset's deltas. Higher values will result in better compression, but also lower the quality. It is recommended to increase this value as much as possible while retaining the visual quality of your deformation goals. > [!NOTE] > It is good practice to first adequately set the **Delta Zero Threshold** property for your project, before tweaking the Compression Level property. |

You can monitor the results of your compression settings by navigating in the ML Deformer Editor's **Details panel** to the **Statistics** property section.

![monitor the ml deformers memory usage in the statistics panel](https://dev.epicgames.com/community/api/documentation/image/2924a4c9-f080-4887-8f1e-5204499fc589)

The **CPU Performance**, **Model - Cooked**, and **GPU Memory** Statistics, give insights into your ML Deformer asset' s performance in game. Here you can reference a list of the available **Memory** and **Performance** statistics relevant to the ML Deformer asset, and a description of their functionality:

> [!NOTE]
> Listed values are estimates, actual values can vary.

| Statistic | Description |
| --- | --- |
| **CPU Performance** | Here you can reference the CPU performance in microseconds (**μs**), so for example, a value of `100` means `0.1` milliseconds. However, most computation time will occur on the GPU and can be viewed in the **GPU Memory** (**Morph Targets**) property or using [Unreal Insights](testing-and-optimizing-your-content\unreal-insights) using the **Morph Targets** category. |
| **Main Memory** | **Model - Cooked**: Displays the estimated amount of memory, in megabytes (**mb**), that the ML Deformer model is using when cooked. **Model - In Editor**: Displays the estimated amount of memory, in megabytes (**mb**), that the ML Deformer model is using in the editor. |
| **GPU Memory** (**Morph Targets**) | Displays the amount of video memory, in megabytes (**mb**), the ML Deformer model is using on the GPU at runtime. When monitoring your ML Deformer's memory usage, this statistic is the most consequential. |

After the training process is complete you can view the results in the ML Deformer's **Testing** mode.

![view the ml deformer results using the testing mode in the toolbar](https://dev.epicgames.com/community/api/documentation/image/fe071670-87ee-440d-92d3-64e49626b2f4)

You can adjust the **Weight** property in the **Visualization** panel to observe the effect of the ML Deformer mesh (right) compared to the linear skinned mesh (left).

[Video: V_fZTtkj](https://dev.epicgames.com/community/api/cms/videos/V_fZTtkj/embed.html)

Enable the **Show Heat Map** property and adjust the Heat Map options in the **Visualization** panel to see a visual representation of the areas of the mesh being deformed by the ML Deformer.

![use the heat map properties to view results in the visualization panel](https://dev.epicgames.com/community/api/documentation/image/c87849e9-641b-4232-ada1-f77ebce8dac6)

## Deformer Blueprint Setup

In order to start using the ML Deformer on a character in a level, you will need to set up the character using the **ML Deformer Component** in Blueprints.

Start by creating an **Actor Blueprint**. In the **Content Browser**, click **Add (+)** > **Blueprint Class**, then select **Actor**. Open the Blueprint after it is created.

![create a new blueprint actor](https://dev.epicgames.com/community/api/documentation/image/29b52a19-5ded-4bd2-99c9-32b68d46970d)

Add your Skeletal Mesh to the Blueprint by dragging it from the Content Browser into the **Components** panel.

![add skeletal mesh to actor blueprint](https://dev.epicgames.com/community/api/documentation/image/ee4a525b-8049-4782-a6c8-554c64105ec1)

Next, add the **MLDeformer Component** by clicking **Add (+)** in the **Components** panel and selecting **MLDeformer**.

![add ml deformer component to actor blueprint](https://dev.epicgames.com/community/api/documentation/image/b129af43-e1c7-434f-9a64-5f00c8ac6ef9)

Select the **MLDeformer Component** and specify your **ML Deformer Asset** in the **Details** panel.

![add ml deformer asset to ml deformer component in the details panel](https://dev.epicgames.com/community/api/documentation/image/692f7c9e-1a64-4c93-a789-a40e5d65bff1)

Lastly, select the **Skeletal Mesh Component** and specify a **Deformer Graph** in the **Mesh Deformer** property.

![add ml deformer graph to the skeletal mesh component in the details panel](https://dev.epicgames.com/community/api/documentation/image/065f37d2-6e62-4d9e-951d-2400bc66acf2)

> [!NOTE]
> If you do not have a Deformer Graph, you can use the example **DefaultMLDeformerGraph** located in the **Engine > Plugins > MLDeformer Content > Deformers** content folder. To access this folder, click on **Settings** in the Content Browser and enable both **Show Engine Content** and **Show Plugin Content**.
>
> ![set content browser filter to show engine content and show plugin content](https://dev.epicgames.com/community/api/documentation/image/998fa8d8-dd2c-4ee5-a3dd-10cd49bf688d)

## More Information

See the following resource for more information about the ML Defoamer system in Unreal Engine.

### ML Deformer Framework

For a more comprehensive overview and reference of the ML Deformer Framework, Editor, and ML Deformer Models, see the following documentation:

- [ML Deformer Framework](ml-deformer-framework-in-unreal-engine.md) — Use the ML Deformer Framework to train Models to make high quality character mesh deformation selections at runtime.

### ML Deformer Example Project

For an interactive example project, that you can use to observe how different models and edits affect the ML Deformer's mesh deformations of a MetaHuman, see the [ML Deformer Sample Project](https://unrealengine-gamedev.ol.epicgames.net/marketplace/en-US/product/ml-deformer-sample).

### Nearest Neighbor Resources

For more information about the experimental Nearest Neighbor ML Deformer training model, see the [Nearest Neighbor Mode EDC blog post](https://dev.epicgames.com/community/learning/tutorials/2lJy/unreal-engine-nearest-neighbor-model).

### Game Developers Conference ML Deformer Demo

To learn more about the ML Deformer system and see a live demo, showcasing the capabilities and functionality of the ML Deformer, see the [State of Unreal | GDC 2023](https://www.youtube.com/live/teTroOAGZjM?feature=share&t=19000) talk.
