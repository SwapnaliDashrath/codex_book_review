-- The fix from the chapter: a database-level policy under every query (PostgreSQL row-level security).
ALTER TABLE videos ENABLE ROW LEVEL SECURITY;
CREATE POLICY videos_isolation ON videos
  USING (owner_id = current_setting('app.user_id', true))
  WITH CHECK (owner_id = current_setting('app.user_id', true));
