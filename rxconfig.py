import reflex as rx

config = rx.Config(
    app_name="DOCU_AI",
    backend_host="127.0.0.1",
    api_url="http://127.0.0.1:8000",
    cors_allowed_origins=[
        "http://localhost:3000",
        "https://sikee18-docuai.hf.space"
    ],
    plugins=[
        rx.plugins.SitemapPlugin(),
        rx.plugins.TailwindV4Plugin(),
    ]
)