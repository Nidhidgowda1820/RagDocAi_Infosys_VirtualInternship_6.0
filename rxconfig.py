import reflex as rx

config = rx.Config(
    app_name="RagDocAi",
    cors_allowed_origins=[
        "https://ragdocai-silver-wood.reflex.run",
        "https://b036a365-c4a8-49fe-89f4-1dcfc43d89e9.fly.dev",
    ],
    plugins=[
        rx.plugins.SitemapPlugin(),
        rx.plugins.TailwindV4Plugin(),
    ]
)