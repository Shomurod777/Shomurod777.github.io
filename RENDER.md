# Render deployment

1. Push this repository to GitHub and connect it to Render as a Blueprint.
2. Select `render.yaml`. Render will create the free web service and generate
   `BOT_WEBHOOK_SECRET`.
3. Enter a newly rotated Telegram token as the `BOT_TOKEN` secret when Render
   asks for it. Never commit the token to GitHub.
4. Deploy the service. Render registers the Telegram webhook automatically;
   `/health` is the service health-check endpoint.

## Free-plan limitations

This Blueprint uses a free web service and Telegram webhooks so Telegram can
send updates to the service. Render may spin a free service down after 15
minutes without inbound traffic; it is not a guaranteed 24/7 bot host. Free
services also have an ephemeral filesystem, so this bot's SQLite database can
be lost after a restart or spin-down. Use an always-on paid worker and
persistent storage (or a suitable external database) if uninterrupted runtime
and durable bot data are required.
