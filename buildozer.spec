[app]

# (str) Title of your application
title = Dark Calculator

# (str) Package name
package.name = darkcalc

# (str) Package domain (needed for android/ios packaging)
package.domain = org.test

# (str) Source code where the main.py live
source.dir = .

# (list) Source files to include (leave empty to include all the files)
source.include_exts = py,png,jpg,kv,atlas

# (str) Application versioning (method 1)
version = 0.1

# (list) Application requirements
# comma separated e.g. requirements = sqlite3,kivy
requirements = python3,kivy

# (str) Supported orientations (one of landscape, portrait or all)
orientation = portrait

# =============================================================================
# Android specific configuration
# =============================================================================

# (bool) Use AndroidX libraries
android.use_androidx = True

# (list) Permissions
android.permissions = INTERNET

# (int) Target Android API, should be as high as possible.
android.api = 33

# (int) Minimum API your APK will support.
android.minapi = 21

# (str) Android NDK version to use
android.ndk = 25b

# (str) Format used to package the app for release (aab or apk)
android.release_format = apk

# (str) Format used to package the app for debug (apk or aar)
android.debug_format = apk

# (list) List of Java .jar files to add to the libs so that pyjnius can access
# android.add_jars = foo.jar,bar.jar

# (list) Gradle dependencies
# android.gradle_dependencies =

# (bool) Enable Android auto backup
android.autobackup = True

[buildozer]
# (int) Log level (0 = error only, 1 = info, 2 = debug (with command output))
log_level = 2

# (int) Display warning if buildozer is run as root (0 = False, 1 = True)
warn_on_root = 1