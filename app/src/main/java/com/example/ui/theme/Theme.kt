package com.example.ui.theme

import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.lightColorScheme
import androidx.compose.runtime.Composable

// Force a beautiful, clean light color scheme for "White Theme Only"
private val SalmanGuardColorScheme = lightColorScheme(
    primary = GuardPrimary,
    secondary = GuardSecondary,
    tertiary = GuardTertiary,
    background = GuardBackground,
    surface = GuardSurface,
    onPrimary = GuardOnPrimary,
    onBackground = GuardOnBackground,
    onSurface = GuardOnSurface,
    error = GuardError
)

@Composable
fun MyApplicationTheme(
    content: @Composable () -> Unit
) {
    // Unconditionally use the bright white theme
    MaterialTheme(
        colorScheme = SalmanGuardColorScheme,
        typography = Typography,
        content = content
    )
}
