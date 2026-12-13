# Using Unreal Engine Remote with Remote Session

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/using-unreal-engine-remote-with-remote-session

> Application Version: 5.8

Replicate inputs from a mobile device on your workstation for testing.

The Remote Session Plugin is meant to replicate the inputs from a mobile device, connected on the same network as your workstation, so you can test your game or app from the editor, or from a locally running packaged version of the game or app. The Unreal Engine Remote app works with the Remote Session Plugin to help you test your game or app.

## Getting the Unreal Engine Remote App for iOS

To get the Unreal Engine Remote App for iOS:

1. Go to the **App Store** on your iOS device.
2. Search for **Unreal Engine Remote**.
3. Tap **Get** to download and install it.

If you're viewing this page on your mobile iOS device, [click here](https://apps.apple.com/app/ue-remote/id1374517532) to download the app directly.

## Getting the Unreal Engine Remote App for Android

To get the Unreal Engine Remote App for Android:

1. Go to the **Google Play Store** on your Android device.
2. Search for **Unreal Engine Remote**.
3. Tap **Install** to download and install it.

If you're viewing this page on your mobile Android device, [click here](https://play.google.com/store/apps/details?id=com.epicgames.UnrealRemote2) to download the app directly.

## Enable Remote Session Plugin

1. In the Unreal Editor, click **Edit > Plugins**. The **Plugins** panel displays. ![Image](https://dev.epicgames.com/community/api/documentation/image/2c331c1a-d90d-43ca-b655-0e2fea73109c)
2. Use the Search bar to locate the Plugin by typing in "RemoteSession".
3. Check the box for **Enabled**. A warning message appears stating that you need to restart the Editor for the change to take effect.
4. Click **Restart Now** to restart the Editor. ![Image](https://dev.epicgames.com/community/api/documentation/image/9e35ca52-c513-47fd-a835-156507ae07b2)

## Connect Play-in-Editor to Unreal Engine Remote

1. In the Unreal Editor, click the vertical ellipsis menu in the Play-In-Editor toolbar. This displays a menu of play state options. Select either **Selected Viewport**, **New Editor Window** (PIE), or **Standalone Game Mobile**. ![Image](https://dev.epicgames.com/community/api/documentation/image/6c0c83c0-208a-4f16-b3f7-25aad59eb077)
2. Start the UE Remote application on your mobile device. ![Image](https://dev.epicgames.com/community/api/documentation/image/fa845734-da66-4c5b-8d0b-c34229c840d2)
3. Tap the auto-discovered session button with your host name. ![Image](https://dev.epicgames.com/community/api/documentation/image/7ced57e7-6aec-4efd-a9c6-0443b6851a11)
4. Alternatively, enter your workstation IP address, then tap Connect. ![Image](https://dev.epicgames.com/community/api/documentation/image/fc3dc273-1de3-413c-acbd-df19869d840b)

You can now control your Play-in-Editor session from your mobile device!
