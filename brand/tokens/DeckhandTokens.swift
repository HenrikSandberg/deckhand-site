// Deckhand design tokens — generated from the brand kit (brand/tokens). Do not edit by hand.
// Semantic roles adapt to light/dark through UIColor/NSColor dynamic providers.

import SwiftUI
#if canImport(UIKit)
import UIKit
#else
import AppKit
#endif

enum DH {
    enum Palette {
        static let midnight50 = Color(.sRGB, red: 0.933, green: 0.941, blue: 0.980)
        static let midnight100 = Color(.sRGB, red: 0.863, green: 0.878, blue: 0.957)
        static let midnight200 = Color(.sRGB, red: 0.718, green: 0.745, blue: 0.902)
        static let midnight300 = Color(.sRGB, red: 0.557, green: 0.596, blue: 0.812)
        static let midnight400 = Color(.sRGB, red: 0.408, green: 0.455, blue: 0.702)
        static let midnight500 = Color(.sRGB, red: 0.294, green: 0.333, blue: 0.588)
        static let midnight600 = Color(.sRGB, red: 0.227, green: 0.263, blue: 0.486)
        static let midnight700 = Color(.sRGB, red: 0.173, green: 0.196, blue: 0.388)
        static let midnight800 = Color(.sRGB, red: 0.110, green: 0.129, blue: 0.286)
        static let midnight900 = Color(.sRGB, red: 0.075, green: 0.090, blue: 0.220)
        static let midnight950 = Color(.sRGB, red: 0.047, green: 0.063, blue: 0.169)
        static let aether50 = Color(.sRGB, red: 0.914, green: 0.992, blue: 0.980)
        static let aether100 = Color(.sRGB, red: 0.812, green: 0.980, blue: 0.957)
        static let aether200 = Color(.sRGB, red: 0.651, green: 0.969, blue: 0.929)
        static let aether300 = Color(.sRGB, red: 0.471, green: 0.902, blue: 0.882)
        static let aether400 = Color(.sRGB, red: 0.322, green: 0.851, blue: 0.839)
        static let aether500 = Color(.sRGB, red: 0.125, green: 0.737, blue: 0.773)
        static let aether600 = Color(.sRGB, red: 0.055, green: 0.604, blue: 0.647)
        static let aether700 = Color(.sRGB, red: 0.035, green: 0.498, blue: 0.549)
        static let aether800 = Color(.sRGB, red: 0.027, green: 0.384, blue: 0.427)
        static let aether900 = Color(.sRGB, red: 0.020, green: 0.267, blue: 0.302)
        static let ink0 = Color(.sRGB, red: 1.000, green: 1.000, blue: 1.000)
        static let ink50 = Color(.sRGB, red: 0.965, green: 0.969, blue: 0.984)
        static let ink100 = Color(.sRGB, red: 0.933, green: 0.941, blue: 0.969)
        static let ink200 = Color(.sRGB, red: 0.847, green: 0.859, blue: 0.910)
        static let ink300 = Color(.sRGB, red: 0.702, green: 0.722, blue: 0.812)
        static let ink400 = Color(.sRGB, red: 0.549, green: 0.573, blue: 0.690)
        static let ink500 = Color(.sRGB, red: 0.384, green: 0.408, blue: 0.541)
        static let ink600 = Color(.sRGB, red: 0.290, green: 0.314, blue: 0.439)
        static let ink700 = Color(.sRGB, red: 0.165, green: 0.184, blue: 0.290)
        static let ink800 = Color(.sRGB, red: 0.110, green: 0.125, blue: 0.212)
        static let ink850 = Color(.sRGB, red: 0.078, green: 0.090, blue: 0.161)
        static let ink900 = Color(.sRGB, red: 0.059, green: 0.071, blue: 0.133)
        static let ink950 = Color(.sRGB, red: 0.043, green: 0.051, blue: 0.102)
        static let ember300 = Color(.sRGB, red: 0.965, green: 0.745, blue: 0.494)
        static let ember400 = Color(.sRGB, red: 0.941, green: 0.627, blue: 0.294)
        static let ember600 = Color(.sRGB, red: 0.761, green: 0.416, blue: 0.110)
        static let ember700 = Color(.sRGB, red: 0.604, green: 0.318, blue: 0.078)
    }

    private static func dynamic(_ light: String, _ dark: String) -> Color {
        #if canImport(UIKit)
        Color(UIColor { $0.userInterfaceStyle == .dark ? UIColor(hex: dark) : UIColor(hex: light) })
        #else
        Color(NSColor(name: nil) { $0.bestMatch(from: [.darkAqua, .aqua]) == .darkAqua ? NSColor(hex: dark) : NSColor(hex: light) })
        #endif
    }

    enum Role {
        static let background = dynamic("#F6F7FB", "#0B0D1A")
        static let surface = dynamic("#FFFFFF", "#141729")
        static let surfaceRaised = dynamic("#EEF0F7", "#1C2036")
        static let border = dynamic("#D8DBE8", "#2A2F4A")
        static let textPrimary = dynamic("#0C102B", "#EEF0F7")
        static let textSecondary = dynamic("#4A5070", "#B3B8CF")
        static let textTertiary = dynamic("#62688A", "#8C92B0")
        static let accent = dynamic("#097F8C", "#52D9D6")
        static let onAccent = dynamic("#FFFFFF", "#0C102B")
        static let accentContainer = dynamic("#CFFAF4", "#05444D")
        static let onAccentContainer = dynamic("#05444D", "#CFFAF4")
        static let brandField = dynamic("#2C3263", "#0C102B")
        static let signal = dynamic("#9A5114", "#F0A04B")
    }

    enum Mana {
        static let w = Color(.sRGB, red: 0.961, green: 0.910, blue: 0.722)
        static let u = Color(.sRGB, red: 0.522, green: 0.741, blue: 0.859)
        static let b = Color(.sRGB, red: 0.659, green: 0.631, blue: 0.588)
        static let r = Color(.sRGB, red: 0.871, green: 0.341, blue: 0.239)
        static let g = Color(.sRGB, red: 0.478, green: 0.678, blue: 0.478)
        static let c = Color(.sRGB, red: 0.780, green: 0.780, blue: 0.722)
    }

    enum Rarity {
        static let common = Color(.sRGB, red: 0.604, green: 0.627, blue: 0.706)
        static let uncommon = Color(.sRGB, red: 0.725, green: 0.780, blue: 0.839)
        static let rare = Color(.sRGB, red: 0.835, green: 0.667, blue: 0.282)
        static let mythic = Color(.sRGB, red: 0.933, green: 0.471, blue: 0.231)
    }

    enum Space {
        static let xxs: CGFloat = 2
        static let xs: CGFloat = 4
        static let s: CGFloat = 8
        static let m: CGFloat = 12
        static let l: CGFloat = 16
        static let xl: CGFloat = 24
        static let xxl: CGFloat = 32
        static let xxxl: CGFloat = 48
    }

    enum Radius {
        static let xs: CGFloat = 4
        static let s: CGFloat = 8
        static let m: CGFloat = 12
        static let l: CGFloat = 16
        static let xl: CGFloat = 24
        /// MTG card corner: width × 0.045, continuous.
        static func card(width: CGFloat) -> CGFloat { width * 0.045 }
    }

    enum Motion {
        static let fast = Animation.snappy(duration: 0.15)
        static let base = Animation.smooth(duration: 0.25)
        static let slow = Animation.smooth(duration: 0.4)
    }
}

#if canImport(UIKit)
private typealias PlatformColor = UIColor
#else
private typealias PlatformColor = NSColor
#endif

private extension PlatformColor {
    convenience init(hex: String) {
        let v = UInt64(hex.dropFirst(), radix: 16) ?? 0
        self.init(srgbRed: CGFloat((v >> 16) & 0xFF) / 255, green: CGFloat((v >> 8) & 0xFF) / 255, blue: CGFloat(v & 0xFF) / 255, alpha: 1)
    }
}
