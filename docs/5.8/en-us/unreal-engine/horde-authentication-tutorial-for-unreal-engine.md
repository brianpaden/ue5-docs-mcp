# Horde Authentication Tutorial

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/horde-authentication-tutorial-for-unreal-engine

> Application Version: 5.8

## Introduction

Horde ships with authentication disabled by default to make it easier to demonstrate and experiment with. Most production deployments will probably want users to log in, and restrict the actions they can perform based on their role.

To do this, Horde supports **[OAuth2](https://oauth.net/2/)** and **[OIDC](https://openid.net/developers/how-connect-works/)**, which is supported by most third party identity providers - including Okta, AWS, Azure, and Google. Configuring an external identity provider is out of scope for this documentation, though the relevant configuration points are touched on in the [Deployment > Server](https://dev.epicgames.com/documentation/unreal-engine/horde-server-for-unreal-engine?application_version=5.8#authentication) page.

If you don't have an existing OIDC-compatible identity provider, Horde includes its own - which this guide covers.

## Prerequisites

* Horde Server installation (see the [Horde Installation Tutorial](https://dev.epicgames.com/documentation/unreal-engine/horde-installation-tutorial-for-unreal-engine?application_version=5.8)).
* A valid certificate, and [HTTPS support](https://dev.epicgames.com/documentation/unreal-engine/horde-server-for-unreal-engine?application_version=5.8#https) enabled on your server.

## Steps

1. In your [server.json](https://dev.epicgames.com/documentation/unreal-engine/horde-orientation-for-unreal-engine?application_version=5.8) file set the `AuthMode` property to `Horde`, and restart the server.
2. The first time you launch the server, you'll be prompted to enter an administrator password.
3. After logging in, there will be an `Accounts` menu item in the `Server` menu. From here, you can manage the users allowed to log in to the server, and the [claims](https://dev.epicgames.com/documentation/unreal-engine/horde-glossary-for-unreal-engine?application_version=5.8#authorization) that they have. Horde's account system uses the `http://epicgames.com/ue/horde/group` claim for groups that a user belongs to, and the dashboard will suggest and autocomplete any groups found in the deployment's configuration files.

There are two standard groups defined in the server's `default.globals.json` file, which is included from the standard `globals.json` file by default: `View` and `Run`.

```
"acl": {
    "entries": [
        {
            "claim": {
                "type": "http://epicgames.com/ue/horde/group", 
                "value": "View"
            },
            "profiles": [
                "default-read"
            ]
        },
        {
            "claim": {
                "type": "http://epicgames.com/ue/horde/group", 
                "value": "Run"
            },
            "profiles": [
                "default-run"
            ]
        }
    ]
}
```

The `default-read` and `default-run` profiles are defined in code (`AclConfig.cs`). You can define your own profiles within the `profiles` element of each [AclConfig](https://dev.epicgames.com/documentation/unreal-engine/horde-schema-for-unreal-engine?application_version=5.8#aclconfig) object.
