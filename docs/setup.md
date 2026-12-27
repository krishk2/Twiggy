# Configuration

Copy `.env.example` to `.env`. Follow [Supabase setup](supabase.md) before
starting the API. Use a dedicated project. Seeding replaces both catalogue
tables. Keep the database URL and Groq key on the server.

Signed-in chat sends search text to Groq. The model can suggest filters only.
Keep medical restrictions in the profile. Free text has limited language
coverage and the menu cannot account for kitchen cross-contact.
Use "reset filters" to clear the current meal restrictions.
The profile remains active. Profile edits clear the cart and invitations.

Delivery estimates combine preparation and travel at 20 km/h. Optional
coordinates override the city centre. Each cart supports one restaurant.
Orders, delivery, group checkout and fees are simulated.

See [deployment](deploy.md) and [current status](../CHECKLIST.md).
