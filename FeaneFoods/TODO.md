# Hikari Bento — Project Checklist

## Backend and database
- [x] Restore Django settings file using environment variables.
- [x] Add production dependencies and Python version.
- [x] Configure Supabase PostgreSQL through `DATABASE_URL`.
- [x] Fix category slug generation.
- [x] Remove false success notifications.
- [x] Add menu search by name, description and category.
- [x] Validate reservation dates and fields.
- [x] Improve Django admin list views and image previews.
- [ ] Correct and verify the Supabase connection string in Vercel.
- [ ] Apply Django migrations to Supabase.
- [ ] Create the production Django admin account.
- [ ] Test a real reservation insert and read-back.

## Website behavior
- [x] Repair menu and booking navigation.
- [x] Make the header search submit a real menu query.
- [x] Make menu item actions lead to table booking.
- [x] Replace dead About and offer links.
- [x] Remove the broken Google Maps API dependency.
- [ ] Confirm every page and responsive layout in the live preview.
- [ ] Decide which cart/account features should be implemented as real functionality rather than navigation shortcuts.

## Deployment
- [x] Configure Vercel root directory and Django framework.
- [x] Add Vercel Python Function entrypoint.
- [x] Configure static file collection and WhiteNoise.
- [x] Add automated Django checks to GitHub Actions.
- [ ] Confirm a successful Vercel preview build.
- [ ] Verify live Django routes and Supabase-backed form submission.
- [ ] Decide when to merge the fix branch into main.

## Operations
- [ ] Configure persistent object storage for menu images.
- [ ] Add verified restaurant location, phone and social links.
- [ ] Review deployment protection before sharing the preview publicly.
