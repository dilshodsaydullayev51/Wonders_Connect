
[app]

title = Wonders Connect
package.name = wondersconnect
package.domain = org.wondersconnect

source.dir = .
source.include_exts = py,kv,png,jpg,atlas

version = 1.0.0

requirements = python3,kivy

orientation = portrait
fullscreen = 0

android.api = 33
android.minapi = 23
android.ndk = 25b

android.archs = arm64-v8a, armeabi-v7a
android.accept_sdk_license = True

[buildozer]

log_level = 2
warn_on_root = 1

