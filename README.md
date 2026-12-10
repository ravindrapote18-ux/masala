# Masala: Android app project

Capacitor project that wraps the Masala recipe app (www/index.html) as a native Android app.

## Option 1: build the APK online (no Android Studio needed)
1. Create a free GitHub account and a new empty repository.
2. Upload every file in this folder to it (drag and drop in the browser works, keep the .github folder).
3. Open the Actions tab, wait for "Build Android APK" to finish (about 5 minutes), open the run
   and download the artifact "masala-debug-apk". Unzip it to get app-debug.apk.
4. Copy app-debug.apk to your phone, open it, and allow "Install unknown apps" when asked.

## Option 2: build on your computer
Requires Node 18+, JDK 17 and Android Studio (for the Android SDK).

    npm install
    npx cap add android
    pip install pillow && python3 scripts/make_icons.py
    npx cap sync android
    cd android && ./gradlew assembleDebug

APK: android/app/build/outputs/apk/debug/app-debug.apk
Or run `npx cap open android` and press Run with a phone or emulator connected.

## Editing the app
Change www/index.html, then run `npx cap sync android` and rebuild.
