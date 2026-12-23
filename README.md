"# bankend_" 

## Private configuration

Copy `.env.example` to `.env` in the backend directory for local development. Set MONGODB_URL and a unique, random SECRET_KEY before startup. Set a persistent CHAT_ENCRYPTION_KEY for stored chats. Preserve any existing private chat key to keep messages readable. Configure the three Cloudinary variables for uploads. Supply production values through the host's secret settings. Never put credentials in frontend variables or commit them.

Password reset email delivery is disabled until a mail provider is configured in the application.
