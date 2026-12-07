[app]
title = SAMAN HUB
package.name = saman_hub
package.domain = uz.samanhub
source.dir = .
source.include_exts = py,kv,png,jpg,atlas,json
version = 0.1.0
requirements = python3,kivy
orientation = portrait
fullscreen = 0

[android]
android.api = 34
android.minapi = 23
android.ndk = 25b
android.archs = armeabi-v7a, arm64-v8a
android.accept_sdk_license = True
android.permissions = INTERNET,POST_NOTIFICATIONS
p4a.bootstrap = sdl2

[buildozer]
log_level = 2
warn_on_root = 1
