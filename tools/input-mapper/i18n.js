export const locales = [
    {
        "code": "en",
        "name": "English",
        "direction": "ltr"
    }
];

export const messages = {
    "en": {
        "controllerButtons": "Controller buttons",
        "noOverride": "No override",
        "controls": "Controls",
        "configuration": "Configuration",
        "help": "Help",
        "settings": "Settings",
        "language": "Language",
        "close": "Close",
        "eyebrow": "Accessories / Custom controls",
        "intro": "Choose a control, then assign your keyboard or mouse inputs.",
        "search": "Search controls",
        "import": "Import INI",
        "reset": "Reset",
        "group0": "Face buttons",
        "group1": "Shoulders",
        "group2": "D-pad",
        "group3": "Left stick",
        "group4": "Right stick",
        "group5": "Touch & utility",
        "select": "Select…",
        "add": "+ Add binding",
        "capture": "Capture",
        "remove": "Remove",
        "builtin": "Built-in: {inputs}",
        "custom": "Custom inputs replace built-in inputs.",
        "noResults": "No controls match your search.",
        "download": "Download INI",
        "copy": "Copy configuration",
        "previewEmpty": "Add a binding to begin.",
        "backControls": "Back to controls",
        "switchGroup": "Switch group",
        "moveFocus": "Move focus",
        "helpIntro": "A few answers to help you get started.",
        "configIntro": "Review your inputs, then copy or download your file.",
        "profileTitleId": "Title ID (optional)",
        "profileTitleIdHelp": "Use the game's exact Title ID for a per-game profile. Leave blank for a shared configuration.",
        "profileTitleIdError": "Use up to 32 characters from A-Z, a-z, 0-9, _ and -.",
        "captureTitle": "Press a key for {action}",
        "cancelCapture": "Cancel capture",
        "keepEditing": "Keep editing",
        "discard": "Discard changes",
        "faq0Question": "How do I assign a key?",
        "faq0Answer": "Choose a group, select Add binding, then Capture or choose a key from the list. Multiple bindings are alternatives.",
        "faq1Question": "Where does my INI file go?",
        "faq1Answer": "Download anyps5-input.ini and put it next to the generated game executable. For another location, set ANYPS5_INPUT_CONFIG to the file path.",
        "faq2Question": "Why does a key not get captured?",
        "faq2Answer": "Browser or system shortcuts may intercept it. Choose it manually from the list. Escape cancels capture; bind Escape using the list.",
        "faq3Question": "Are my edits saved automatically?",
        "faq3Answer": "Input edits stay in memory: copy or download before reloading. Only your language choice is saved in this browser. Unconfigured actions keep their defaults.",
        "skip": "Skip to content",
        "mainNav": "Main navigation",
        "groups": "Control groups",
        "find": "Find an action",
        "clock": "Local time",
        "output": "Configuration output",
        "captureHelp": "Capture uses physical key positions. Escape cancels capture; choose Escape from the list to assign it. Some browser and system shortcuts require manual selection.",
        "replaceTitle": "Discard unsaved changes?",
        "replaceHelp": "Copy or download your configuration first if you want to keep it.",
        "captureCancelled": "Capture cancelled.",
        "captureBlur": "Capture cancelled because the window lost focus.",
        "captured": "Captured {value} for {action}.",
        "resetDone": "Configuration reset.",
        "importRejected": "Import rejected",
        "importRead": "Import read successfully",
        "line": "Line {line}: {message}",
        "preserved": "Your current configuration has been preserved.",
        "imported": "Imported {name}.",
        "importFailed": "Import failed: {message}",
        "fileTooLarge": "INI file must be smaller than 1 MiB.",
        "invalidUtf8": "The file must be valid UTF-8 text.",
        "downloaded": "Configuration download requested.",
        "copied": "Configuration copied.",
        "clipboardFailed": "Clipboard unavailable. Copy the selected preview with Ctrl+C.",
        "noScript": "Enable JavaScript to use this configurator.",
        "noDefault": "no keyboard or mouse input",
        "bindingLabel": "{action} binding {number}",
        "typeLabel": "{binding} input type",
        "valueLabel": "{binding} input value",
        "addLabel": "Add binding to {action}",
        "captureLabel": "Capture key for {binding}",
        "removeLabel": "Remove {binding}",
        "searchOptions": "Search options",
        "noOptions": "No matching options."
    }
};

export function translate(locale, key, values = {}) {
    const text = messages[locale]?.[key] ?? messages.en[key] ?? key;
    return text.replace(/\{(\w+)\}/gu, (match, name) => String(values[name] ?? match));
}

export function diagnostic(locale, message) {
    return message;
}

export function initialLocale(savedLocale) {
    return 'en';
}
