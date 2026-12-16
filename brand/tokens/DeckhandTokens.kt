// Deckhand design tokens — generated from the brand kit (brand/tokens). Do not edit by hand.
package com.henriksandberg.deckhand.ui.theme

import androidx.compose.material3.darkColorScheme
import androidx.compose.material3.lightColorScheme
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.unit.dp

object DH {
    object Palette {
        val Midnight50 = Color(0xFFEEF0FA)
        val Midnight100 = Color(0xFFDCE0F4)
        val Midnight200 = Color(0xFFB7BEE6)
        val Midnight300 = Color(0xFF8E98CF)
        val Midnight400 = Color(0xFF6874B3)
        val Midnight500 = Color(0xFF4B5596)
        val Midnight600 = Color(0xFF3A437C)
        val Midnight700 = Color(0xFF2C3263)
        val Midnight800 = Color(0xFF1C2149)
        val Midnight900 = Color(0xFF131738)
        val Midnight950 = Color(0xFF0C102B)
        val Aether50 = Color(0xFFE9FDFA)
        val Aether100 = Color(0xFFCFFAF4)
        val Aether200 = Color(0xFFA6F7ED)
        val Aether300 = Color(0xFF78E6E1)
        val Aether400 = Color(0xFF52D9D6)
        val Aether500 = Color(0xFF20BCC5)
        val Aether600 = Color(0xFF0E9AA5)
        val Aether700 = Color(0xFF097F8C)
        val Aether800 = Color(0xFF07626D)
        val Aether900 = Color(0xFF05444D)
        val Ink0 = Color(0xFFFFFFFF)
        val Ink50 = Color(0xFFF6F7FB)
        val Ink100 = Color(0xFFEEF0F7)
        val Ink200 = Color(0xFFD8DBE8)
        val Ink300 = Color(0xFFB3B8CF)
        val Ink400 = Color(0xFF8C92B0)
        val Ink500 = Color(0xFF62688A)
        val Ink600 = Color(0xFF4A5070)
        val Ink700 = Color(0xFF2A2F4A)
        val Ink800 = Color(0xFF1C2036)
        val Ink850 = Color(0xFF141729)
        val Ink900 = Color(0xFF0F1222)
        val Ink950 = Color(0xFF0B0D1A)
        val Ember300 = Color(0xFFF6BE7E)
        val Ember400 = Color(0xFFF0A04B)
        val Ember600 = Color(0xFFC26A1C)
        val Ember700 = Color(0xFF9A5114)
    }

    object Mana {
        val W = Color(0xFFF5E8B8)
        val U = Color(0xFF85BDDB)
        val B = Color(0xFFA8A196)
        val R = Color(0xFFDE573D)
        val G = Color(0xFF7AAD7A)
        val C = Color(0xFFC7C7B8)
    }

    object Rarity {
        val Common = Color(0xFF9AA0B4)
        val Uncommon = Color(0xFFB9C7D6)
        val Rare = Color(0xFFD5AA48)
        val Mythic = Color(0xFFEE783B)
    }

    object Space {
        val XXS = 2.dp
        val XS = 4.dp
        val S = 8.dp
        val M = 12.dp
        val L = 16.dp
        val XL = 24.dp
        val XXL = 32.dp
        val XXXL = 48.dp
    }

    object Radius {
        val XS = 4.dp
        val S = 8.dp
        val M = 12.dp
        val L = 16.dp
        val XL = 24.dp
    }

    object MotionMs {
        const val FAST = 150
        const val BASE = 250
        const val SLOW = 400
    }

    /** Brand scheme. Default on every device; Material You dynamic colour is the user's opt-in. */
    val LightScheme = lightColorScheme(
        primary = Color(0xFF097F8C),
        onPrimary = Color(0xFFFFFFFF),
        primaryContainer = Color(0xFFCFFAF4),
        onPrimaryContainer = Color(0xFF05444D),
        secondary = Color(0xFF3A437C),
        onSecondary = Color(0xFFFFFFFF),
        secondaryContainer = Color(0xFFDCE0F4),
        onSecondaryContainer = Color(0xFF0C102B),
        tertiary = Color(0xFF9A5114),
        onTertiary = Color(0xFFFFFFFF),
        background = Color(0xFFF6F7FB),
        onBackground = Color(0xFF0C102B),
        surface = Color(0xFFF6F7FB),
        onSurface = Color(0xFF0C102B),
        surfaceContainerLowest = Color(0xFFFFFFFF),
        surfaceContainerLow = Color(0xFFFFFFFF),
        surfaceContainer = Color(0xFFFFFFFF),
        surfaceContainerHigh = Color(0xFFEEF0F7),
        surfaceContainerHighest = Color(0xFFD8DBE8),
        surfaceVariant = Color(0xFFEEF0F7),
        onSurfaceVariant = Color(0xFF4A5070),
        outline = Color(0xFF62688A),
        outlineVariant = Color(0xFFD8DBE8),
    )

    val DarkScheme = darkColorScheme(
        primary = Color(0xFF52D9D6),
        onPrimary = Color(0xFF0C102B),
        primaryContainer = Color(0xFF05444D),
        onPrimaryContainer = Color(0xFFCFFAF4),
        secondary = Color(0xFFB7BEE6),
        onSecondary = Color(0xFF0C102B),
        secondaryContainer = Color(0xFF2C3263),
        onSecondaryContainer = Color(0xFFDCE0F4),
        tertiary = Color(0xFFF0A04B),
        onTertiary = Color(0xFF0C102B),
        background = Color(0xFF0B0D1A),
        onBackground = Color(0xFFEEF0F7),
        surface = Color(0xFF0B0D1A),
        onSurface = Color(0xFFEEF0F7),
        surfaceContainerLowest = Color(0xFF0B0D1A),
        surfaceContainerLow = Color(0xFF0F1222),
        surfaceContainer = Color(0xFF141729),
        surfaceContainerHigh = Color(0xFF1C2036),
        surfaceContainerHighest = Color(0xFF2A2F4A),
        surfaceVariant = Color(0xFF1C2036),
        onSurfaceVariant = Color(0xFFB3B8CF),
        outline = Color(0xFF62688A),
        outlineVariant = Color(0xFF2A2F4A),
    )
}
