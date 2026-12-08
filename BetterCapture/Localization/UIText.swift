import SwiftUI

enum UIText {
    static func string(_ key: String) -> String {
        String(localized: String.LocalizationValue(stringLiteral: key))
    }

    static func format(_ key: String, _ arguments: CVarArg...) -> String {
        String(format: string(key), locale: Locale.current, arguments: arguments)
    }
}

extension Text {
    /// Localizes a string that is already resolved in code, using it as the strings key.
    init(l10n key: String) {
        self.init(LocalizedStringKey(key))
    }
}
