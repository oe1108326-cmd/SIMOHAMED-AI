import os

os.makedirs("app/src/main/java/com/simohamed/ai", exist_ok=True)
os.makedirs("app/src/main/res/xml", exist_ok=True)
os.makedirs("app/src/main/res/values", exist_ok=True)

files = {
    "settings.gradle": 'pluginManagement { repositories { google(); mavenCentral(); gradlePluginPortal() } }\ndependencyResolutionManagement { repositoriesMode.set(RepositoriesMode.FAIL_ON_PROJECT_REPOS); repositories { google(); mavenCentral() } }\nrootProject.name = "SIMOHAMED-AI"\ninclude ":app"',
    "build.gradle": 'plugins { id "com.android.application" version "8.2.2" apply false; id "org.jetbrains.kotlin.android" version "1.9.22" apply false }',
    "gradle.properties": "org.gradle.jvmargs=-Xmx2048m\nandroid.useAndroidX=true",
    "app/build.gradle": 'plugins { id "com.android.application"; id "org.jetbrains.kotlin.android" }\nandroid { namespace "com.simohamed.ai"; compileSdk 34; defaultConfig { applicationId "com.simohamed.ai"; minSdk 26; targetSdk 34; versionCode 1; versionName "1.0" }; compileOptions { sourceCompatibility JavaVersion.VERSION_17; targetCompatibility JavaVersion.VERSION_17 }; kotlinOptions { jvmTarget = "17" } }\ndependencies { implementation "androidx.core:core-ktx:1.12.0"; implementation "androidx.appcompat:appcompat:1.6.1"; implementation "com.google.android.material:material:1.11.0"; implementation "org.jetbrains.kotlinx:kotlinx-coroutines-android:1.7.3" }',
    "app/src/main/res/values/strings.xml": '<resources><string name="app_name">SIMOHAMED AI</string><string name="acc">SIMOHAMED AI Control</string></resources>',
    "app/src/main/res/xml/acc.xml": '<accessibility-service xmlns:android="http://android.com" android:description="@string/acc" android:accessibilityEventTypes="typeAllMask" android:accessibilityFlags="flagDefault" android:canRetrieveWindowContent="true" android:canPerformGestures="true"/>',
    "app/src/main/AndroidManifest.xml": '''<manifest xmlns:android="http://android.com">
    <uses-permission android:name="android.permission.INTERNET"/><uses-permission android:name="android.permission.ACCESS_NETWORK_STATE"/>
    <uses-permission android:name="android.permission.RECORD_AUDIO"/><uses-permission android:name="android.permission.SYSTEM_ALERT_WINDOW"/>
    <uses-permission android:name="android.permission.FOREGROUND_SERVICE"/><uses-permission android:name="android.permission.FOREGROUND_SERVICE_SPECIAL_USE"/>
    <uses-permission android:name="android.permission.CAMERA"/><uses-permission android:name="android.permission.QUERY_ALL_PACKAGES"/>
    <application android:label="@string/app_name" android:theme="@style/Theme.MaterialComponents.DayNight.NoActionBar">
        <activity android:name=".MainActivity" android:exported="true"><intent-filter><action android:name="android.intent.action.MAIN"/><category android:name="android.intent.category.LAUNCHER"/></intent-filter></activity>
        <service android:name=".BubbleService" android:exported="false" android:foregroundServiceType="specialUse"/>
        <service android:name=".ControlService" android:permission="android.permission.BIND_ACCESSIBILITY_SERVICE" android:exported="true"><intent-filter><action android:name="android.accessibilityservice.AccessibilityService"/></intent-filter><meta-data android:name="android.accessibilityservice" android:resource="@xml/acc"/></service>
    </application></manifest>'''
}

for path, content in files.items():
    with open(path, "w") as f:
        f.write(content)
