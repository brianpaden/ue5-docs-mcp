# Android Virtual Keyboard

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/setting-up-android-virtual-keyboard-in-unreal-engine-projects

> Application Version: 5.8

Going over setting up the Android Virtual Keyboard.

All **Unreal Engine** (UE) Android-based projects offer support for using either the standard pop up dialog input box or the operating system's virtual keyboard. The following document shows how to set up and call either virtual keyboard in your UE projects.

![New Keyboard Input](https://dev.epicgames.com/community/api/documentation/image/ec3eb33d-52f4-4582-80e9-877044c08a0f)

_New Keyboard Input_

![Old Keyboard Input](https://dev.epicgames.com/community/api/documentation/image/7fe66f1b-6091-45e8-a0e7-a6eee2cdaafb)

_Old Keyboard Input_

## Steps

To enable the Virtual Keyboard in your project, you will need to do the following:

1. From the **Main Menu** go to **Edit** and then click on the **Project Settings** option. ![Open Project Settings](https://dev.epicgames.com/community/api/documentation/image/b6cb4880-06d8-45a5-86d3-0b9a61f8a8ee)
2. In the **Project Settings** menu go to **Platforms > Android** and under the **APK Packaging** section look for and click on the check mark box next to the **Enable improved virtual keyboard** option to enable it. ![Enable improved virtual keyboard](https://dev.epicgames.com/community/api/documentation/image/427368af-f575-4e68-82fe-8315b55f8727) *Click for full image.*
3. Right-click in the **Content Browser** and then go to **User Interface > Widget Blueprint** option, giving this new Blueprint a name of **InputText**. ![Create Widget Blueprint](https://dev.epicgames.com/community/api/documentation/image/1dab65cf-0ea2-47f9-a36b-12430570729d) *Click for full image.*
4. Double - click on the **Input Text** UMG widget to open it up and from the **Palette** drag a **TextBox** into the UMG graph. ![Drag Text Box Widget](https://dev.epicgames.com/community/api/documentation/image/0a664860-2798-4bdc-9583-20d81dd836a8) *Click for full image.*
5. Position the **TextBox** so that it is in the middle of the **Canvas** panel and then press the **Compile** and **Save** buttons. ![Set position Text Box widget and compile](https://dev.epicgames.com/community/api/documentation/image/17c24096-ba54-4f28-8dbd-d4f10bb9454f) *Click for full image.* > [!NOTE] > Keep in mind that your application is responsible for ensuring input elements are visible and not obscured behind the virtual keyboard. You can use the supplied **OnVirtualKeyboardShown** and **OnVirtualKeyboardHidden** event handlers to make sure that UI elements do not obscure the virtual keyboard.
6. Open up the **Level Blueprint** and add the following nodes to the **Event Graph**. **Event Begin Play** **Create Widget** **Add to Viewport** ![Add nodes to the Event Graph](https://dev.epicgames.com/community/api/documentation/image/69dedc5a-755b-4765-89f2-ea3764661e73) *Click for full image.*
7. Connect the **Event Begin Play** node to the **Create Widget** node and then connect the **Create Widget** node to the **Add Viewport** node. When completed your **Level Blueprint** should look like the following image. ![Set Blueprint Script for Widget](https://dev.epicgames.com/community/api/documentation/image/d278b69c-ccb4-4928-bfe6-5be4e211a2e1) *Click for full image.*
8. Next, in the **Create Widget Blueprint** node, in the **Class** input, add the **InputText** Widget Blueprint that was created earlier. ![Set Blueprint Script for Widget](https://dev.epicgames.com/community/api/documentation/image/f854798b-7164-4032-8b5a-544e1d1b19fb) *Click for full image.*
9. Save the level, giving it a name of **AndroidVirtualKeyboard** then open up your **Project Settings** and go to **Maps & Modes**. In the **Default Maps** input the **AndroidVirtualKeyboard** map into the **Editor Startup Map** and the **Game Default Map**. ![Set Default Maps options](https://dev.epicgames.com/community/api/documentation/image/0e1a6a2d-add2-459b-91ee-de596fe6de68) *Click for full image.*
10. Click on the **Platforms** button small and from the displayed list, select the Android device you want to deploy your UE project to.

![Deploy Project to the Device](https://dev.epicgames.com/community/api/documentation/image/7e5106b4-b8d9-4177-aff5-c796a939fb0e)

_Deploy Project to the Device_

*Click for full image.*

## End Result

Once your project launches on your Android device, press on the text input box and when you do, you should now be able to input the text you want using the Android system keyboard like in the following video.

[Video: 0_lt1thon3](https://dev.epicgames.com/community/api/cms/videos/0_lt1thon3/embed.html)

You can also disable the virtual keyboard using the **Android.NewKeyboard** console variable followed by one of the following numbers. Doing this is particularly useful when the user is using a language requiring a different IME (Input Method Editor).

| Command Name | Input | Description |
| --- | --- | --- |
| **Android.NewKeyboard** | 0 | Uses the check mark box setting that was set in the UE editor. |
| **Android.NewKeyboard** | 1 | Forces the new keyboard to be used. |
| **Android.NewKeyboard** | 2 | Forces the dialog to be used. |
