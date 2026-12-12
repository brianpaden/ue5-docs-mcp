# Using the ASIS Client Library

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/using-the-asis-client-library-in-unreal-engine

> Application Version: 5.8

The **Client** is a separate Android app that binds to the packaged Unreal service and drives the views. It links against the two generated AARs (`asiscommon` and `asisclientlib`) and uses the `com.epicgames.asis.asisclientlib` API. The example client is the reference implementation, and you can find it in the `{Project_Name}\Binaries\Android\ExampleUseCase_{Project_Name}\` folder.

## Add the Libraries

The client app depends on the generated AARs from `{Project_Name}\Binaries\Android\`:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "java",
  "title": "",
  "code_preview": "dependencies {\n    implementation files(&#39;libs/asiscommon-&lt;ver&gt;.aar&#39;)\n    implementation files(&#39;libs/asisclientlib-&lt;ver&gt;.aar&#39;)\n}\n",
  "lines_of_code": 4,
  "id": 223741,
  "url_signature": "eyJzbmlwcGV0X2lkIjoyMjM3NDEsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMTo1Mjo0MiswMDowMCJ9--27e5ae3de03993a81be918b073b8163817de14be75d04c53767dd5e59a90f241",
  "settings": {
    "is_hidden": false
  }
}
```

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "The example client’s Gradle scripts already reference <code class=\"inline-code\">:asiscommon</code> and <code class=\"inline-code\">:asisclientlib</code> and rebuilt them on <code class=\"inline-code\">assembleDebug</code>.",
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

### Create the Connection

An ASISConnection is created with `ConnectionBuilder` and represents the bound link to the service. The service package name is provided at package time as `BuildConfig.ASISPackageName`.

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "java",
  "title": "",
  "code_preview": "mServiceConnection = new ASISConnection.ConnectionBuilder(this)\n        .withServicePackageName(BuildConfig.ASISPackageName)\n        .withServiceClassName(&quot;com.epicgames.asis.UnrealSharedInstanceService&quot;)\n        .withConnectionId(&quot;mainActivity&quot;)\n        .withConnectionListener(this)\n        .withEngineMessageListener(this)\n        .withOverridePropagateAlpha(true)\n        .build();",
  "lines_of_code": 8,
  "id": 223742,
  "url_signature": "eyJzbmlwcGV0X2lkIjoyMjM3NDIsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMTo1Mjo0MiswMDowMCJ9--09db3fae2300aa1dd2885c04749c5bb23dbd9feb6120ca263a506193d3c4eb5a",
  "settings": {
    "is_hidden": false
  }
}
```

Below is an example of how you would implement the two listener interfaces:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "java",
  "title": "",
  "code_preview": "// ASISConnection.ASISConnectionCallBacks\n@Override public void onConnectionSuccess()\n   { /* safe to attach views now */ }\n@Override public void onServiceDisconnected()\n { /* the service went away */ }\n// ASISConnection.EngineMessagesListener\n@Override public void onEngineMessage(Message message)\n { /* messages forwarded from the engine */ }",
  "lines_of_code": 8,
  "id": 223743,
  "url_signature": "eyJzbmlwcGV0X2lkIjoyMjM3NDMsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMTo1Mjo0MiswMDowMCJ9--2bb2d3d42613b9529ccf476b20caab2da69f7d705a280b540bb091e0103359ff",
  "settings": {
    "is_hidden": false
  }
}
```

Bind and unbind with the Activity lifecycle using this:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "java",
  "title": "",
  "code_preview": "@Override protected void onStart()\n{\n    super.onStart();\n    ServiceConnection.bindToUnrealInstanceService();\n}\n\n@Override protected void onStop()  \n{\n    mServiceConnection.unbindToUnrealInstanceService();\n    super.onStop();\n",
  "lines_of_code": 11,
  "id": 223744,
  "url_signature": "eyJzbmlwcGV0X2lkIjoyMjM3NDQsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMTo1Mjo0MiswMDowMCJ9--7f0fff30932c1b71dc0f70fe3366932cb80e00f231853ef22afff24975b8426b",
  "settings": {
    "is_hidden": false
  }
}
```

### Attach Views

Rather than managing surfaces directly, wrap each Android SurfaceView / TextureView in an `ASISMainViewClient` (the primary view) or `ASISExtraViewClient` (an extra view, identified by a client ID). Both implement the ASISView interface and are created with a builder.

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "java",
  "title": "",
  "code_preview": "// The main view — backed by a SurfaceView here.\nASISView mainView = new ASISMainViewClient.Builder(mServiceConnection, mSurfaceView) \n        .withTransparency(true)\n        .withTouchSupport()\n        .build();\n\n// An extra view with client ID 1 — backed by a TextureView, half-rate.\nASISView extraView1 = new ASISExtraViewClient.Builder(\n            mServiceConnection, mTextureView) mTextureView1), /*clientId=*/1)\n        .withTransparency(true)\n",
  "lines_of_code": 19,
  "id": 223745,
  "url_signature": "eyJzbmlwcGV0X2lkIjoyMjM3NDUsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMTo1Mjo0MiswMDowMCJ9--2648d2435829f91c13cfa204560f0130eda506a46145ae30adc837a8aff44aef",
  "settings": {
    "is_hidden": false
  }
}
```

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "The <b>Client ID</b> on each <code class=\"inline-code\">ASISExtraViewClient</code> must match the ID the engine uses when it registers the view’s source: <code class=\"inline-code\">RegisterCameraForAsis</code> / <code class=\"inline-code\">RegisterPlayerControllerForAsis</code> / <code class=\"inline-code\">RegisterGameForAsis</code>. ",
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

### The ASISView Interface

Once built, drive each view through `ASISView`:

| Method | Purpose |
| --- | --- |
| `activateView()` | Attach the view's surface to the service and start rendering into it. |
| `deActivateView()` | Detach the surface; stops rendering that view. |
| `changeRenderInterval(int)` | Change the frame-skip interval for this view at runtime (extra views). |
| `setClientId(int)` | Reassign the client ID (extra views). |
| `forceResurface()` | Force the underlying surface to be destroyed and recreated (useful for SurfaceView after visibility changes). |
| `reInitView(View)` | Rebind to a new / replaced Android View. |
| `doCleanup()` | Release resources for the view. |
| `getBaseView()` | Access the underlying ViewResource. |

### Sending Data and Commands to the Engine

The connection can push data / commands and forward input directly. Below is an example of this.

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "java",
  "title": "",
  "code_preview": "mServiceConnection.sendData(&quot;color&quot;, someColorObject);\nmServiceConnection.consoleCommand(&quot;stat fps&quot;);        \nmServiceConnection.sendTouchEvent(motionEvent, attachId);\n",
  "lines_of_code": 3,
  "id": 223746,
  "url_signature": "eyJzbmlwcGV0X2lkIjoyMjM3NDYsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMTo1Mjo0MiswMDowMCJ9--235e0e7b9f7f6e406dd9ac882e870364ee3db73808778fe6bae44cee429ae62c",
  "settings": {
    "is_hidden": false
  }
}
```

### Lower-level Connection API

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "This is optional.",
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

If you are not using the `ASISMainViewClient` / `ASISExtraViewClient` wrappers, you can drive surfaces directly on `ASISConnection`. The high-level view clients call these for you and manage the Surface lifecycle. You should prefer their usage unless you need direct control.

| Method | Purpose |
| --- | --- |
| `attachSurfaceToService(Surface)` -> `attachId` | Attach the main surface. |
| `attachExtraView(int clientId, Surface, int renderInterval)` -> `attachId` | Attach an extra view surface. |
| `detachView(int attachId)` / `detachSurfaceFromService(int attachId, Callback)` | Detach a view / surface. |
| `setRenderInterval(int attachId, int)` | Change render interval by attach ID. |
| `sendResizeSurface(int attachId, int width, int height)` | Notify the engine a surface resized. |

## The Attach Sequence

A view exists only when both halves for a client ID are present: the Android surface (attached from the client) and a registered client source (registered on the engine). They may arrive in either order — whichever comes second triggers view creation.

The engine holds an early surface as a pending window until the source registers (and vice versa).

![Image](https://dev.epicgames.com/community/api/documentation/image/db450291-a60c-4248-a2d4-11deacdeb1bc)

## Frame-rate Control (Render Interval)

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "The render interval applies exclusively to extra views.",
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

The main view always renders every engine tick and is not affected by these settings.

Extra views can render at a fraction of the main-loop rate to save GPU time, using a **render interval N**. This draws one frame every N engine ticks. You can set it to one of the following:

- **1** draws every tick (default).
- **2** every other tick.
- **N** ever Nth tick.

In the engine, you can set it like this:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "java",
  "title": "",
  "code_preview": "UAndroidSingleInstanceServiceBPLibrary::SetRenderInterval(/*ClientId=*/2, /*RenderInterval=*/3);",
  "lines_of_code": 1,
  "id": 223747,
  "url_signature": "eyJzbmlwcGV0X2lkIjoyMjM3NDcsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMTo1Mjo0MiswMDowMCJ9--398c28d08c340736404d3d631e7cc751e508e64068d14a6f93b81b5d8681769d",
  "settings": {
    "is_hidden": false
  }
}
```

Also, render interval can be changed from the Client app like this:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "java",
  "title": "",
  "code_preview": "mView.changeRenderInterval(/*RenderInterval=*/3)\n",
  "lines_of_code": 1,
  "id": 223748,
  "url_signature": "eyJzbmlwcGV0X2lkIjoyMjM3NDgsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMTo1Mjo0MiswMDowMCJ9--c2954bcf95449e0fef218aabe499bf090693e5fc5a08b164f381a29fa45f4c7a",
  "settings": {
    "is_hidden": false
  }
}
```
