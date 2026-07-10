package com.example.ui

import android.widget.Toast
import androidx.compose.foundation.background
import androidx.compose.foundation.clickable
import androidx.compose.foundation.layout.*
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material3.*
import androidx.compose.runtime.*
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.graphics.Brush
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.input.PasswordVisualTransformation
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import com.google.firebase.auth.FirebaseAuth
import kotlinx.coroutines.launch

val PrimaryColor = Color(0xFF0C3E29)
val PrimaryDarkColor = Color(0xFF08291A)
val AccentColor = Color(0xFFD4AF37)
val BackgroundColor = Color(0xFFE8F5E9)
val TextDark = Color(0xFF1F2937)

enum class AuthTab { LOGIN, SIGNUP, FORGOT }

@OptIn(ExperimentalMaterial3Api::class)
@Composable
fun AuthScreen(onAuthSuccess: () -> Unit) {
    var currentTab by remember { mutableStateOf(AuthTab.LOGIN) }
    
    val context = LocalContext.current
    val auth = FirebaseAuth.getInstance()
    val scope = rememberCoroutineScope()
    
    var email by remember { mutableStateOf("") }
    var password by remember { mutableStateOf("") }
    var name by remember { mutableStateOf("") }
    var isLoading by remember { mutableStateOf(false) }

    Box(
        modifier = Modifier
            .fillMaxSize()
            .background(BackgroundColor)
            .padding(24.dp),
        contentAlignment = Alignment.Center
    ) {
        Card(
            modifier = Modifier.fillMaxWidth(0.95f),
            colors = CardDefaults.cardColors(containerColor = Color.White),
            shape = RoundedCornerShape(16.dp),
            elevation = CardDefaults.cardElevation(defaultElevation = 10.dp)
        ) {
            Column(
                modifier = Modifier
                    .fillMaxWidth()
                    .padding(32.dp),
                horizontalAlignment = Alignment.CenterHorizontally
            ) {
                Text(
                    text = "SALMAN GUARD",
                    fontSize = 24.sp,
                    fontWeight = FontWeight.Bold,
                    color = PrimaryColor,
                    textAlign = TextAlign.Center
                )
                Text(
                    text = "Login to start your security",
                    fontSize = 14.sp,
                    color = Color.Gray,
                    textAlign = TextAlign.Center,
                    modifier = Modifier.padding(bottom = 32.dp)
                )

                if (currentTab == AuthTab.SIGNUP) {
                    OutlinedTextField(
                        value = name,
                        onValueChange = { name = it },
                        placeholder = { Text("Full Name") },
                        modifier = Modifier
                            .fillMaxWidth()
                            .padding(bottom = 16.dp),
                        singleLine = true,
                        colors = OutlinedTextFieldDefaults.colors(
                            unfocusedContainerColor = Color(0xFFF3F4F6),
                            focusedContainerColor = Color(0xFFF3F4F6),
                            unfocusedBorderColor = Color.Transparent,
                            focusedBorderColor = PrimaryColor
                        ),
                        shape = RoundedCornerShape(8.dp)
                    )
                }

                OutlinedTextField(
                    value = email,
                    onValueChange = { email = it },
                    placeholder = { Text(if (currentTab == AuthTab.FORGOT) "Enter Email" else "Email") },
                    modifier = Modifier
                        .fillMaxWidth()
                        .padding(bottom = 16.dp),
                    singleLine = true,
                    colors = OutlinedTextFieldDefaults.colors(
                        unfocusedContainerColor = Color(0xFFF3F4F6),
                        focusedContainerColor = Color(0xFFF3F4F6),
                        unfocusedBorderColor = Color.Transparent,
                        focusedBorderColor = PrimaryColor
                    ),
                    shape = RoundedCornerShape(8.dp)
                )

                if (currentTab != AuthTab.FORGOT) {
                    OutlinedTextField(
                        value = password,
                        onValueChange = { password = it },
                        placeholder = { Text("Password") },
                        modifier = Modifier
                            .fillMaxWidth()
                            .padding(bottom = 16.dp),
                        singleLine = true,
                        visualTransformation = PasswordVisualTransformation(),
                        colors = OutlinedTextFieldDefaults.colors(
                            unfocusedContainerColor = Color(0xFFF3F4F6),
                            focusedContainerColor = Color(0xFFF3F4F6),
                            unfocusedBorderColor = Color.Transparent,
                            focusedBorderColor = PrimaryColor
                        ),
                        shape = RoundedCornerShape(8.dp)
                    )
                }

                Button(
                    onClick = {
                        if (email.isEmpty() || (currentTab != AuthTab.FORGOT && password.isEmpty())) {
                            Toast.makeText(context, "Please fill all fields", Toast.LENGTH_SHORT).show()
                            return@Button
                        }
                        
                        isLoading = true
                        when (currentTab) {
                            AuthTab.LOGIN -> {
                                auth.signInWithEmailAndPassword(email.trim(), password)
                                    .addOnCompleteListener { task ->
                                        isLoading = false
                                        if (task.isSuccessful) {
                                            onAuthSuccess()
                                        } else {
                                            Toast.makeText(context, "Login failed: ${task.exception?.message}", Toast.LENGTH_LONG).show()
                                        }
                                    }
                            }
                            AuthTab.SIGNUP -> {
                                auth.createUserWithEmailAndPassword(email.trim(), password)
                                    .addOnCompleteListener { task ->
                                        if (task.isSuccessful) {
                                            val uid = task.result?.user?.uid
                                            if (uid != null) {
                                                kotlinx.coroutines.CoroutineScope(kotlinx.coroutines.Dispatchers.IO).launch {
                                                    com.example.network.FirebaseSyncManager.saveUser(uid, email.trim(), name.trim())
                                                    kotlinx.coroutines.withContext(kotlinx.coroutines.Dispatchers.Main) {
                                                        isLoading = false
                                                        onAuthSuccess()
                                                    }
                                                }
                                            } else {
                                                isLoading = false
                                                onAuthSuccess()
                                            }
                                        } else {
                                            isLoading = false
                                            Toast.makeText(context, "Signup failed: ${task.exception?.message}", Toast.LENGTH_LONG).show()
                                        }
                                    }
                            }
                            AuthTab.FORGOT -> {
                                auth.sendPasswordResetEmail(email.trim())
                                    .addOnCompleteListener { task ->
                                        isLoading = false
                                        if (task.isSuccessful) {
                                            Toast.makeText(context, "Reset link sent to your email!", Toast.LENGTH_LONG).show()
                                            currentTab = AuthTab.LOGIN
                                        } else {
                                            Toast.makeText(context, "Failed: ${task.exception?.message}", Toast.LENGTH_LONG).show()
                                        }
                                    }
                            }
                        }
                    },
                    modifier = Modifier
                        .fillMaxWidth()
                        .height(50.dp)
                        .padding(top = 8.dp),
                    colors = ButtonDefaults.buttonColors(containerColor = Color.Transparent),
                    contentPadding = PaddingValues(),
                    shape = RoundedCornerShape(8.dp),
                    enabled = !isLoading
                ) {
                    Box(
                        modifier = Modifier
                            .fillMaxSize()
                            .background(Brush.linearGradient(colors = listOf(PrimaryColor, Color(0xFF155D3E)))),
                        contentAlignment = Alignment.Center
                    ) {
                        if (isLoading) {
                            CircularProgressIndicator(color = Color.White, modifier = Modifier.size(24.dp))
                        } else {
                            Text(
                                text = when (currentTab) {
                                    AuthTab.LOGIN -> "Log In"
                                    AuthTab.SIGNUP -> "Sign Up"
                                    AuthTab.FORGOT -> "Reset Link"
                                },
                                color = Color.White,
                                fontSize = 16.sp,
                                fontWeight = FontWeight.Bold
                            )
                        }
                    }
                }

                Spacer(modifier = Modifier.height(24.dp))

                when (currentTab) {
                    AuthTab.LOGIN -> {
                        Text(
                            text = "Forgot Password?",
                            color = AccentColor,
                            fontWeight = FontWeight.Bold,
                            modifier = Modifier.clickable { currentTab = AuthTab.FORGOT }
                        )
                        Spacer(modifier = Modifier.height(16.dp))
                        Row {
                            Text("Don't have an account? ", color = Color.Gray)
                            Text(
                                text = "Sign Up",
                                color = AccentColor,
                                fontWeight = FontWeight.Bold,
                                modifier = Modifier.clickable { currentTab = AuthTab.SIGNUP }
                            )
                        }
                    }
                    AuthTab.SIGNUP -> {
                        Row {
                            Text("Already have an account? ", color = Color.Gray)
                            Text(
                                text = "Log In",
                                color = AccentColor,
                                fontWeight = FontWeight.Bold,
                                modifier = Modifier.clickable { currentTab = AuthTab.LOGIN }
                            )
                        }
                    }
                    AuthTab.FORGOT -> {
                        Text(
                            text = "Back to Login",
                            color = AccentColor,
                            fontWeight = FontWeight.Bold,
                            modifier = Modifier.clickable { currentTab = AuthTab.LOGIN }
                        )
                    }
                }
            }
        }
    }
}
