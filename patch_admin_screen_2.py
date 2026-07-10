import re

with open('app/src/main/java/com/example/MainActivity.kt', 'r') as f:
    content = f.read()

# I want to append the card for users at the end of AdminPanelScreen's LazyColumn
# AdminPanelScreen has a LazyColumn that ends around line 600.
# The structure is:
#                     }
#                 }
#             }
#         }
#     }
# }
# @OptIn(ExperimentalMaterial3Api::class)
# @Composable
# fun UserDashboardScreen

users_ui = """        item {
            Card(
                modifier = Modifier.fillMaxWidth(),
                colors = CardDefaults.cardColors(containerColor = MaterialTheme.colorScheme.surface),
                border = CardDefaults.outlinedCardBorder()
            ) {
                Column(modifier = Modifier.padding(16.dp)) {
                    Text(
                        text = "ব্যবহারকারী তালিকা (Total: ${viewModel.allUsers.size})",
                        fontWeight = FontWeight.Bold,
                        fontSize = 16.sp,
                        color = MaterialTheme.colorScheme.primary,
                        modifier = Modifier.padding(bottom = 16.dp)
                    )
                    
                    if (viewModel.allUsers.isEmpty()) {
                        Text(
                            text = "কোনো ব্যবহারকারী পাওয়া যায়নি",
                            color = MaterialTheme.colorScheme.secondary,
                            modifier = Modifier.padding(vertical = 8.dp)
                        )
                    } else {
                        viewModel.allUsers.forEach { user ->
                            Card(
                                modifier = Modifier
                                    .fillMaxWidth()
                                    .padding(vertical = 4.dp),
                                colors = CardDefaults.cardColors(containerColor = MaterialTheme.colorScheme.background),
                                elevation = CardDefaults.cardElevation(defaultElevation = 1.dp)
                            ) {
                                Column(modifier = Modifier.padding(12.dp)) {
                                    Text(
                                        text = "নাম: ${user.name.ifEmpty { "N/A" }}",
                                        fontWeight = FontWeight.Bold,
                                        fontSize = 14.sp
                                    )
                                    Spacer(modifier = Modifier.height(4.dp))
                                    Text(
                                        text = "ইমেইল: ${user.email.ifEmpty { "N/A" }}",
                                        fontSize = 12.sp,
                                        color = MaterialTheme.colorScheme.secondary
                                    )
                                }
                            }
                        }
                    }
                }
            }
        }
    }
}
@OptIn(ExperimentalMaterial3Api::class)
@Composable
fun UserDashboardScreen"""

content = content.replace("""                    }
                }
            }
        }
    }
}

@OptIn(ExperimentalMaterial3Api::class)
@Composable
fun UserDashboardScreen""", users_ui)

with open('app/src/main/java/com/example/MainActivity.kt', 'w') as f:
    f.write(content)
