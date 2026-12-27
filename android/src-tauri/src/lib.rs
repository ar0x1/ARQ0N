//! ARQ0N for Android. The HUD (frontend/) does the work; this shell adds
//! the phone's own speech recognizer and voice (VoicePlugin.kt), since Android's
//! WebView has no Web Speech API.

use tauri::plugin::{Builder, TauriPlugin};
use tauri::Runtime;

fn voice<R: Runtime>() -> TauriPlugin<R> {
    Builder::new("arq0nvoice")
        .setup(|_app, _api| {
            #[cfg(target_os = "android")]
            _api.register_android_plugin("com.arq0n.phone", "VoicePlugin")?;
            Ok(())
        })
        .build()
}

/// The phone's own brain: Gemma on the phone, and AI services a web page can't call.
fn brain<R: Runtime>() -> TauriPlugin<R> {
    Builder::new("arq0nbrain")
        .setup(|_app, _api| {
            #[cfg(target_os = "android")]
            _api.register_android_plugin("com.arq0n.phone", "BrainPlugin")?;
            Ok(())
        })
        .build()
}

/// Pilot: does things in other apps for you, once Android's Accessibility switch is on.
fn pilot<R: Runtime>() -> TauriPlugin<R> {
    Builder::new("arq0npilot")
        .setup(|_app, _api| {
            #[cfg(target_os = "android")]
            _api.register_android_plugin("com.arq0n.phone", "PilotPlugin")?;
            Ok(())
        })
        .build()
}

/// Instant commands that need no AI: open an app, alarms, timers, music, volume, flashlight.
fn command<R: Runtime>() -> TauriPlugin<R> {
    Builder::new("arq0ncommand")
        .setup(|_app, _api| {
            #[cfg(target_os = "android")]
            _api.register_android_plugin("com.arq0n.phone", "CommandPlugin")?;
            Ok(())
        })
        .build()
}

/// ARQ0N's own updates: download a new version from this project's releases, open Android's installer.
fn update<R: Runtime>() -> TauriPlugin<R> {
    Builder::new("arq0nupdate")
        .setup(|_app, _api| {
            #[cfg(target_os = "android")]
            _api.register_android_plugin("com.arq0n.phone", "UpdatePlugin")?;
            Ok(())
        })
        .build()
}

#[cfg_attr(mobile, tauri::mobile_entry_point)]
pub fn run() {
    tauri::Builder::default()
        .plugin(voice())
        .plugin(brain())
        .plugin(pilot())
        .plugin(command())
        .plugin(update())
        .run(tauri::generate_context!())
        .expect("error while running ARQ0N");
}
