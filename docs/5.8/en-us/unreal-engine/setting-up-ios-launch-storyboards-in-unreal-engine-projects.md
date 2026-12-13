# iOS Launch Storyboards

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/setting-up-ios-launch-storyboards-in-unreal-engine-projects

> Application Version: 5.8

Setting up launch screen storyboards in your Unreal Engine projects for iOS

**Launch Storyboards** are launch screens for iOS applications. Unlike traditional launch screens, which are static images, storyboards support animation, and are capable of scaling to fit the resolution and DPI of the user's device. Developers can use this to create highly polished launch screens with relative ease that fit a wide range of devices. This how-to will walk you through implementing storyboards in your own **Unreal Engine (UE)** projects.

> [!NOTE]
> Storyboards are mandatory for all apps for both the App Store and Apple Arcade. Apple no longer accept submissions featuring static launch screens.

## Simple Launch Storyboards

It is recommended that you create a fully featured custom storyboard using the sections below. UE provides a method for creating simple, single-image storyboards for placeholder and testing purposes, ensuring that you always have a way of packaging a valid iOS project. This workflow can be used in any operating system, regardless of whether you are creating a C++ project or not.

To configure a simple storyboard, open **Project Settings** and navigate to the **Platforms** > **iOS** > **Launch Screen** section.

![LaunchScreenImage](https://dev.epicgames.com/community/api/documentation/image/ea4b77a4-678a-4270-aa39-5e7004733dea)

If you leave **Custom Launch Storyboard** unchecked, the image provided in **Launch Screen Image** will be converted into a storyboard when you build your project. An image with the Unreal Engine logo is provided by default as a fallback.

### Guidelines for Images

Launch screen images must be PNG files with no alpha channel. It is a good idea to make the dimensions square (for example, 2048x2048) so that they can scale and crop to the largest number of devices as easily as possible.

## Creating a Custom Launch Storyboard in Xcode

To create a custom storyboard, you will need a Mac with Xcode. You do not need to create a C++ project in Unreal Engine to follow these steps, but you will need Xcode to generate the storyboard.

## Setting Up an Xcode Project

If you are creating a C++ project, you can create your launch screen directly in the Xcode project for your UE game. Alternatively, you can create your launch screen in any valid Xcode project outside of your UE project and move it into UE later. This is useful if you want to keep your storyboard project separate for organizational reasons, or if you are creating a Blueprint project.

Follow these steps to create a stand-alone Xcode project:

1. Open **Xcode** and click **File** > **New** > **Project**. ![New Xcode Project](https://dev.epicgames.com/community/api/documentation/image/8322f1b2-8e8f-49c4-b562-3047b6165963) *Click to enlarge image.*
2. In the templates menu, make sure you are creating an **iOS** project, then click **Single View App**, then **Next**. ![Select Single View App](https://dev.epicgames.com/community/api/documentation/image/a9d58e45-d2d9-4306-b4cd-05b90ec3ba0a) *Click to enlarge image.*
3. In the options menu, fill in your product name, organization name, and organization identifier. In this example, this results in a **Bundle Identifier** of *com.EpicGames.TestLaunchStoryboard*.
4. In the **User Interface** dropdown, click **Storyboard**. Once you have filled out all necessary information, click **Next**. ![App Options](https://dev.epicgames.com/community/api/documentation/image/99a5f405-15f5-4748-ac00-e452795ae78a) *Click to enlarge image.*
5. Place your new project in a folder that is convenient. In this example, it will be in `Users/UserName/Xcode Projects`.

You will not need to compile this project. You are only making this project for the sake of creating the storyboard, which we will manually move to our UE project.

## Creating the Launch Storyboard

Now that we have a project set up, follow these steps to create the storyboard that you will use for your launch screen:

1. In the **Project Navigator**, right-click your **Project**, click **New Group**, and create a new group called **Storyboard**. ![Storyboard Group](https://dev.epicgames.com/community/api/documentation/image/a407b46f-61a3-427e-b038-dc3f9c0b2789)
2. Click **File** > **New File...** ![New File](https://dev.epicgames.com/community/api/documentation/image/408ab381-4a20-4ed7-b640-8a4d5978004a) *Click to enlarge image.*
3. In the file template menu, navigate to the **User Interface** section, select **Launch Screen**, then click **Next**. ![Launch Screen](https://dev.epicgames.com/community/api/documentation/image/971b4a53-4706-4a34-873e-69ac02bfa3fc) *Click to enlarge image.*
4. Save the file when prompted. Place it in the **Storyboard** folder, making sure it is in the group of the same name, and change the name of the file to **LaunchScreen**, with no spaces. ![Image](https://dev.epicgames.com/community/api/documentation/image/5c6740d4-40fe-4dc6-b5f9-327addf45143) *Click to enlarge image.*
5. Click the **Create** button to finish creating the storyboard. A file called LaunchScreen.storyboard will appear in your **Storyboard Group**, with a simple text label and a copyright notice. ![Image](https://dev.epicgames.com/community/api/documentation/image/5dccee95-a7ed-4167-9adc-c4b268739f02) *Click to enlarge image.*
6. Select the **View Controller**. In the Identity Inspector, set the **Storyboard ID** to "LaunchScreen." Under the **Restoration ID** section, check the **Use Storyboard ID** checkbox. ![Image](https://dev.epicgames.com/community/api/documentation/image/c79befee-5027-4614-8b08-c41f3b04bb54) *Click to enlarge image.*

> [!WARNING]
> Setting the Storyboard and Restoration IDs for the View Controller is necessary for the storyboard to be recognized on startup. If you skip this step, the application will hang on a black screen before displaying the storyboard.

## Adding an Image to the Launch Storyboard

The storyboard created in the previous section is functional enough that it could be used in your project as is. In this section, we will add an image to the storyboard so that you know how to integrate outside assets into your Xcode project.

1. Create an image to serve as the background for the storyboard. This image should be a PNG with no transparency.
2. In the **Project Navigator**, right-click the **Storyboard** group, click **New Group**, and call your new group **Assets**.
3. In **Finder**, make sure there is an **Assets** folder inside the **Storyboard** folder, and place your PNG in the **Assets** folder. ![Image](https://dev.epicgames.com/community/api/documentation/image/548c7859-8357-412a-8e11-6142525b9167) *Click to enlarge image.*
4. Drag your PNG into the **Assets** group in the **Project Navigator** to add it to the Xcode project. ![Image](https://dev.epicgames.com/community/api/documentation/image/edb0ba44-2fe2-45e7-b2db-2aa17a37387f)
5. Click the **+** (plus) button at the top of the Xcode window to open the **library**. ![Image](https://dev.epicgames.com/community/api/documentation/image/d4e3c047-bbbc-437e-9cc4-258ad87b2017) *Click to enlarge image.*
6. In the **library**, locate the **Image View** object, then drag it into your **Storyboard**. It will replace the default **View** and all of the text populating it. ![Image](https://dev.epicgames.com/community/api/documentation/image/d72044a1-c195-4d19-a4bc-d0fbebf6409c) *Click to enlarge image.*
7. Select **Image View**, then in the **Attributes panel**, click the source **Image** dropdown and select your PNG. If the Attributes panel is not shown, click the icon that looks like a chevron with a line through it, next to the **Ruler** icon. ![Image](https://dev.epicgames.com/community/api/documentation/image/3237faf4-b275-45d6-8bc8-295cc6ad3197) *Click to enlarge image.*
8. In the **Attributes panel**, set the **Content Mode** to **Aspect Fill**. ![Image](https://dev.epicgames.com/community/api/documentation/image/ae5836ef-f0e9-43f4-baeb-24050c9a39d1)
9. Select the **Size Inspector** by clicking the **Ruler** icon. Click all four **Constraints** in the **Autoresizing** section. This will ensure that the Image View resizes based on all four directions. ![Image](https://dev.epicgames.com/community/api/documentation/image/da7ea2bd-1b26-43c0-b428-47d120929e9b) *Click to enlarge image.*

As long as the image is located somewhere in your Xcode project, your Image View will be able to utilize it. However, we recommend keeping the image in an Assets folder for the purpose of adding it to your Unreal Engine project per the next section.

### Image Guidelines

We recommend using square images for launch storyboards for the sake of maximizing compatibility with a wide range of aspect ratios. However, if you are targeting a specific device or a specific aspect ratio, you can tailor your images to fit that aspect ratio safely.

## Adding the Custom Storyboard

To add your storyboard to the UE project:

1. Create a folder in your engine install directory called `Project/Build/IOS/Resources/Interface`.
2. Locate the **Storyboard** folder for your Xcode project in **Finder**.
3. Copy both **LaunchScreen.storyboard** and the accompanying **Assets** folder into `Project/Build/IOS/Resources/Interface`. ![Image](https://dev.epicgames.com/community/api/documentation/image/69b4246f-107d-486c-8b3a-c49baf052aac) *Click to enlarge image.* > [!NOTE] > If you do not have the required files in the Project folder, the system will fall back to the Engine directory to look for them instead.
4. In the **Unreal Editor**, open **Project Settings** and navigate to **Platforms** > **iOS** > **Launch Screen**.
5. Enable the **Custom Launch Storyboard** checkbox. ![Enable Custom Storyboard](https://dev.epicgames.com/community/api/documentation/image/6293aefd-8b08-4e00-bc53-33dfda9238d1)

Now when you package your iOS project, instead of using the default launch storyboard, the project will use the custom storyboard you placed in the `IOS/Resources/Graphics` folder. While the Xcode project does not depend on a specific folder structure for referencing the image file, the UE project requires it to be located in an Assets folder alongside the LaunchScreen.storyboard file.

## Further Reading

After following this guide, you should have everything you need to implement a basic launch storyboard in your UE project. For additional information about configuring and editing storyboards for iOS, refer to Apple's documentation for [launch screens](https://developer.apple.com/design/human-interface-guidelines/ios/visual-design/launch-screen/) and [storyboards](https://developer.apple.com/library/archive/documentation/ToolsLanguages/Conceptual/Xcode_Overview/DesigningwithStoryboards.html).
