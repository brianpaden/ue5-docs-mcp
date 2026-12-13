# Remote Control Presets and Web Application

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/remote-control-presets-and-web-application-for-unreal-engine

> Application Version: 5.8

Collect and organize UI parameters and functions into a Remote Control Preset and connect them to widgets in a web application.

With **Remote Control Preset**, collect and organize any UI parameters or functions in a single panel and expose them to the [Remote Control API](remote-control-for-unreal-engine.md). These parameters and functions can be connected to widgets in a companion web application provided by the **Remote Control Web Interface** plugin to control the engine remotely. This web application has a built-in UI editor so you can customize its interface without any additional code to create or format it.

Since this is a web application, you can run multiple clients at the same time. Any properties that are modified in one client will have their changes propagated through the web server to all the other clients. This can help create a collaborative workflow in a live environment.

![GIF of light direction rotating when controlled using a Remote Control widget](https://d1iv7db44yhgxn.cloudfront.net/documentation/images/b3d2cd59-259a-40fb-a17f-7d06c42e692d/rem-con.gif)

## - [Getting Started with Remote Control Presets](getting-started-with-remote-control-presets-in-unreal-engine.md) — With Remote Control Preset, collect and organize any UI parameters or functions in a single panel and expose them to the Remote Control API. - [Remote Control Protocols](remote-control-protocols-in-unreal-engine.md) — With Remote Control Protocols you can bind protocol input data to exposed properties, to control them through external devices.

- [Remote Control Web Application](remote-control-web-application-for-unreal-engine.md) — Learn how to control the engine through the companion Remote Control Web Application and use its built-in UI editor to create your own UI without any additional code to create or format it.

- [Remote Control Panel Reference](remote-control-panel-reference-for-unreal-engine.md) — This page outlines the interface elements and options contained within the Remote Control Panel.
