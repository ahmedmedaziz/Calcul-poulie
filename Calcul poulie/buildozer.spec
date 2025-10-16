[app]
title = Calculateur Courroies
package.name = courroiecalc
package.domain = org.courroie

source.dir = .
source.include_exts = py,png,jpg,kv,atlas

version = 0.1
requirements = python3,kivy

[buildozer]
log_level = 2

[app]
presplash.filename = %(source.dir)s/presplash.png
icon.filename = %(source.dir)s/icon.png

android.permissions = 
android.api = 30
android.minapi = 21
android.ndk = 25b
android.sdk = 28

# Configuration Kivy
osx.python_version = 3
osx.kivy_version = 2.1.0

[app]
# Orientation
orientation = portrait

# Services
services = 

# Android specific
android.accept_sdk_license = True